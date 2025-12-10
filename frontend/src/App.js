import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [forecasts, setForecasts] = useState([]);
  const [prediction, setPrediction] = useState(null);

  useEffect(() => {
    axios.get('/api/forecasts/')
      .then(response => {
        setForecasts(response.data);
      })
      .catch(error => {
        console.error('There was an error fetching the forecasts!', error);
      });

    axios.get('/api/prediction/')
      .then(response => {
        setPrediction(response.data);
      })
      .catch(error => {
        console.error('There was an error fetching the prediction!', error);
      });
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>연간 전망</h1>
        <button onClick={() => window.open('https://notebooklm.google.com/notebook/01b9717d-2bc2-406c-a5b1-33bada9c2931', '_blank')}>
          챗봇
        </button>
      </header>
      <main>
        {prediction && (
          <div className="prediction">
            <h2>연말 예측</h2>
            <p>예상 매출: {prediction.predicted_sales ? parseFloat(prediction.predicted_sales).toFixed(2) : 'N/A'}</p>
            <p>예상 영업이익: {prediction.predicted_operating_profit ? parseFloat(prediction.predicted_operating_profit).toFixed(2) : 'N/A'}</p>
          </div>
        )}
        <h2>전망 이력</h2>
        {forecasts.length > 0 ? (
          <table>
            <thead>
              <tr>
                <th>산출일자</th>
                <th>담당자</th>
                <th>수주</th>
                <th>매출</th>
                <th>변동비</th>
                <th>고정비</th>
                <th>매출총이익</th>
                <th>영업이익</th>
                <th>메모</th>
              </tr>
            </thead>
            <tbody>
              {forecasts.map(forecast => (
                <tr key={forecast.id}>
                  <td>{forecast.calculation_date}</td>
                  <td>{forecast.recipient}</td>
                  <td>{forecast.order_intake}</td>
                  <td>{forecast.sales}</td>
                  <td>{forecast.variable_cost}</td>
                  <td>{forecast.fixed_cost}</td>
                  <td>{forecast.gross_profit}</td>
                  <td>{forecast.operating_profit}</td>
                  <td>{forecast.memo}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <p>데이터가 없습니다.</p>
        )}
      </main>
    </div>
  );
}

export default App;
