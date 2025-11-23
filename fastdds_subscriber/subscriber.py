import fastdds
import time
import os

os.environ['ROS_DOMAIN_ID'] = '0' # Tüm DDS katılımcıları aynı ID'yi kullanmalı

class MySubscriberListener(fastdds.DataReaderListener):
    def __init__(self):
        super().__init__()
        self.message_count = 0

    def on_data_available(self, reader):
        sample_info = fastdds.SampleInfo()
        data = fastdds.HelloWorld()
        if reader.take_next_sample(data, sample_info) == fastdds.RETCODE_OK:
            if sample_info.valid_data:
                self.message_count += 1
                print(f"[Python Subscriber] Mesaj alindi ({self.message_count}): Index={data.index()}, Mesaj='{data.message()}'")
            else: print("[Python Subscriber] Geçersiz veri örneği.")
        else: print("[Python Subscriber] Veri okunamadı.")

participant = fastdds.DomainParticipantFactory.get_instance().create_participant(0, fastdds.PARTICIPANT_DEFAULT)
if participant is None: print("[ERROR] Fast DDS Participant oluşturulamadı."); exit()

type_support = fastdds.TypeSupport(fastdds.HelloWorldPubSubType())
participant.register_type(type_support)

subscriber = participant.create_subscriber(fastdds.SUBSCRIBER_DEFAULT, None)
if subscriber is None: print("[ERROR] Fast DDS Subscriber oluşturulamadı."); exit()

topic = participant.create_topic("HelloWorldTopic", type_support.get_type_name(), fastdds.TOPIC_DEFAULT)
if topic is None: print("[ERROR] Fast DDS Topic oluşturulamadı."); exit()

listener = MySubscriberListener()
reader = subscriber.create_datareader(topic, fastdds.DATAREADER_DEFAULT, listener)
if reader is None: print("[ERROR] Fast DDS DataReader oluşturulamadı."); exit()

print("[Python Subscriber] Fast DDS Subscriber basladi, mesaj bekleniyor...")

try:
    while True: time.sleep(1)
except KeyboardInterrupt: print("[Python Subscriber] Subscriber durduruluyor.")
finally:
    if participant is not None:
        participant.delete_contained_entities()
        fastdds.DomainParticipantFactory.get_instance().delete_participant(participant)
    print("[Python Subscriber] Subscriber tamamlandi.")