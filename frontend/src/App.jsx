import { useState, useEffect } from 'react'
import './App.css'
import { loginKaro, setMantra, getSabMakans, createMakan, getProjektoKhulasa } from './api'

function App() {
  const [token, setToken] = useState(null)
  const [naam, setNaam] = useState('')
  const [paswad, setPaswad] = useState('')
  const [makans, setMakans] = useState([])
  const [nayaMakan, setNayaMakan] = useState('')
  const [error, setError] = useState('')

  const handleLogin = async (e) => {
    e.preventDefault()
    try {
      const data = await loginKaro(naam, paswad)
      setToken(data.access)
      setMantra(data.access)
      fetchMakans()
    } catch (err) {
      setError('Galat password ya username bhai')
    }
  }

  const fetchMakans = async () => {
    try {
      const data = await getSabMakans()
      setMakans(data)
    } catch (err) {
      console.error("Kuch to gadbad hai", err)
    }
  }

  const handleCreateMakan = async () => {
    if (!nayaMakan) return
    try {
      await createMakan({ naam: nayaMakan })
      setNayaMakan('')
      fetchMakans()
    } catch (err) {
      console.error("Nahi ban paya makan", err)
    }
  }

  if (!token) {
    return (
      <div className="card">
        <h1>NexusFlow: Login Karo</h1>
        <form onSubmit={handleLogin}>
          <input 
            type="text" 
            placeholder="Apna Naam Likho" 
            value={naam} 
            onChange={(e) => setNaam(e.target.value)} 
          />
          <br/>
          <input 
            type="password" 
            placeholder="Chupke Se Password" 
            value={paswad} 
            onChange={(e) => setPaswad(e.target.value)} 
          />
          <br/>
          <button type="submit">Ghuso Andar</button>
        </form>
        {error && <p style={{color: 'red', fontSize: '20px', fontWeight: 'bold'}}>{error}</p>}
      </div>
    )
  }

  return (
    <div className="container">
      <h1>Aapke Makans (Workspaces)</h1>
      
      <div className="creation-zone" style={{border: '5px dotted yellow', padding: '20px'}}>
        <h2>Naya Makan Banao</h2>
        <input 
          value={nayaMakan} 
          onChange={(e) => setNayaMakan(e.target.value)} 
          placeholder="New Makan Name"
        />
        <button onClick={handleCreateMakan}>Bana Do</button>
      </div>

      <div className="list-zone">
        {makans.map(m => (
            <div key={m.id} style={{
                backgroundColor: 'pink', 
                margin: '10px', 
                padding: '10px', 
                border: '3px solid blue',
                transform: `rotate(${Math.random() * 4 - 2}deg)` // weird rotation
            }}>
                <h3>🏠 {m.naam}</h3>
                <p>Malik: {m.malik.username}</p>
            </div>
        ))}
      </div>
    </div>
  )
}

export default App
