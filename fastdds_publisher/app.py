import streamlit as st
import fastdds
import time
import os

os.environ['ROS_DOMAIN_ID'] = '0' # Tüm DDS katılımcıları aynı ID'yi kullanmalı

st.set_page_config(layout="wide")
st.title("Fast DDS Interactive Publisher (Streamlit)")

participant = None
publisher_ = None
topic_ = None
writer_ = None
msg_ = fastdds.HelloWorld()
current_index = 0

def setup_fastdds_publisher():
    global participant, publisher_, topic_, writer_, msg_, current_index
    if participant is not None: return True

    try:
        participant = fastdds.DomainParticipantFactory.get_instance().create_participant(0, fastdds.PARTICIPANT_DEFAULT)
        if participant is None: st.error("Fast DDS Participant oluşturulamadı."); return False

        type_support = fastdds.TypeSupport(fastdds.HelloWorldPubSubType())
        participant.register_type(type_support)

        publisher_ = participant.create_publisher(fastdds.PUBLISHER_DEFAULT, None)
        if publisher_ is None: st.error("Fast DDS Publisher oluşturulamadı."); return False

        topic_ = participant.create_topic("HelloWorldTopic", type_support.get_type_name(), fastdds.TOPIC_DEFAULT)
        if topic_ is None: st.error("Fast DDS Topic oluşturulamadı."); return False

        writer_ = publisher_.create_datawriter(topic_, fastdds.DATAWRITER_DEFAULT, None)
        if writer_ is None: st.error("Fast DDS DataWriter oluşturulamadı."); return False

        st.success("Fast DDS Publisher başarıyla başlatıldı!")
        return True
    except Exception as e:
        st.error(f"Fast DDS Publisher başlatılırken hata oluştu: {e}"); return False

if setup_fastdds_publisher():
    st.sidebar.subheader("Veri Gönder")
    message_to_send = st.sidebar.text_input("Mesaj içeriği:", "Merhaba Fast DDS Streamlit!")
    num_messages = st.sidebar.slider("Gönderilecek mesaj sayısı:", 1, 10, 1)
    delay_s = st.sidebar.slider("Mesajlar arası gecikme (saniye):", 0.1, 2.0, 0.5)

    if st.sidebar.button("Mesajları Gönder"):
        if writer_ is not None:
            st.write(f"**'{message_to_send}'** mesajı {num_messages} kez gönderiliyor...")
            for i in range(num_messages):
                current_index += 1
                msg_.message(message_to_send)
                msg_.index(current_index)
                writer_.write(msg_)
                st.info(f"Gönderildi: Index={current_index}, Mesaj='{message_to_send}'")
                time.sleep(delay_s)
            st.success("Tüm mesajlar gönderildi!")
        else: st.warning("Publisher henüz hazır değil.")
    st.sidebar.markdown("---")
    st.sidebar.text("Fast DDS İletişim Durumu: Aktif")
    st.sidebar.text(f"Mevcut Index: {current_index}")
else: st.warning("Fast DDS Publisher başlatılamadı. Lütfen logları kontrol edin.")
st.info("Bu Streamlit uygulaması, Fast DDS kullanarak dağıtık bir ağa mesaj yayınlar.")