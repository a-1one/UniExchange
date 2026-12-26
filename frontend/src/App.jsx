
import { useEffect } from 'react'
import { supabase } from './lib/supabase'

function App() {
  useEffect(() => {
    async function testConnection() {
      const { data, error } = await supabase
        .from('connection_test')
        .select('*')

      if (error) {
        console.log('Supabase response:', error.message)
      } else {
        console.log('Supabase connected!', data)
      }
    }

    testConnection()
  }, [])

  return (
    <div className="min-h-screen flex items-center justify-center">
      <h1 className="text-5xl font-bold text-purple-700">
        UniExchange 💜
      </h1>
    </div>
  )
}

export default App
