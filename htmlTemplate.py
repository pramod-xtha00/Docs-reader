

css = '''
<style>

.chat-message {
    padding: 1.5rem;
    border-radius: 0.5rem;
    margin-bottom: 1rem;
    display: flex;
}

.chat-message.user{
    background-color: #2b313e;

}

.chat-message.bot{
    background-color: #475063;

}

.chat-message.avatar{
    width: 15%;

}

.chat-message .avatar img{
    max-width: 100px;
    max-height: 100px;
    border-radius: 50%;
    object-fit:  cover;
}
.chat-message .message{
    width: 85%;
    padding: 0 1.5rem;
    color: #fff;
}

'''
bot_template ='''
<div class="chat-message bot">
        <div class="avatar">
            <img src="https://arjancodes.com/_astro/how-to-build-a-simple-discord-bot-leading.1JGv7MUV.jpeg" alt="sorry">
        </div>
        <div class="message"> {{MSG}} </div>
    </div>

'''

user_template = '''

<div class="chat-message user">
        <div class="avatar">
            <img src="https://static.vecteezy.com/system/resources/previews/051/270/245/non_2x/cartoon-people-avatar-minimalist-human-avatar-versatile-icon-for-online-projects-an-avatar-for-the-profile-picture-of-someone-vector.jpg" alt="sorry">
        </div>
        <div class="message"> {{MSG}} </div>
    </div>
'''
