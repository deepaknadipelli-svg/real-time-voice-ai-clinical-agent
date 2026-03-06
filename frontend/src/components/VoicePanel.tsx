import React from "react";
import {useState} from 'react'
import axios from 'axios'

export default function VoicePanel(){

const [text,setText] = useState("")
const [response,setResponse] = useState("")

async function send(){
 const res = await axios.post("http://localhost:8000/voice/process",{text})
 setResponse(res.data.response)
}

return(
<div className="voice-card">
<input 
value={text}
onChange={e=>setText(e.target.value)}
placeholder="Speak or type request..."
/>

<button onClick={send}>Send</button>

<div className="response">
{response}
</div>
</div>
)
}
