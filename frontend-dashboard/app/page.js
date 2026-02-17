'use client'

import { useEffect, useState } from 'react'

export default function Page() {
  const [risk, setRisk] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    async function load() {
      try {
        const res = await fetch('http://127.0.0.1:8000/prediction')
        const data = await res.json()
        setRisk(data.risk)
      } catch (e) {
        setError('Backend not reachable')
      }
    }

    load()
    const id = setInterval(load, 2000)
    return () => clearInterval(id)
  }, [])

  if (error) {
    return <h1 style={{color:'red'}}>{error}</h1>
  }

  if (risk === null) {
    return <h1 style={{color:'white'}}>Loading...</h1>
  }

  const color =
    risk > 0.7 ? 'red' :
    risk > 0.4 ? 'orange' :
    'green'

  return (
    <div style={{
      background:'#0f172a',
      height:'100vh',
      display:'flex',
      justifyContent:'center',
      alignItems:'center',
      flexDirection:'column',
      color:'white'
    }}>

      <h1>🏭 Digital Twin Dashboard</h1>

      <h2 style={{color,fontSize:'64px'}}>
        {(risk*100).toFixed(1)}%
      </h2>

      <h3 style={{color}}>
        {risk>0.7?'CRITICAL':risk>0.4?'WARNING':'HEALTHY'}
      </h3>

    </div>
  )
}
