import {useState} from 'react';
import axios from 'axios';

export default function Home() {
  const [text, setText] = useState('');
  const [query, setQuery] = useState('');
  const [answer, setAnswer] = useState('');

  const ingest = async () => {
    await axios.post(process.env.NEXT_PUBLIC_BACKEND_URL + '/api/ingest', {text});
    alert('Text sent to backend for ingestion (local mock).');
  };

  const ask = async () => {
    const res = await axios.post(process.env.NEXT_PUBLIC_BACKEND_URL + '/api/qa', {query, text});
    setAnswer(res.data.answer);
  };

  return (
    <div style={{padding:40,fontFamily:'Arial'}}>
      <h1>Interactive Study Tool — MVP</h1>
      <p>Paste chapter text (or summary) below and press Ingest.</p>
      <textarea rows={8} cols={80} value={text} onChange={e=>setText(e.target.value)} />
      <br/>
      <button onClick={ingest}>Ingest</button>
      <hr/>
      <h3>Ask a question</h3>
      <input value={query} onChange={e=>setQuery(e.target.value)} style={{width:400}}/>
      <button onClick={ask}>Ask</button>
      <pre style={{whiteSpace:'pre-wrap',marginTop:20}}>{answer}</pre>
    </div>
  )
}
