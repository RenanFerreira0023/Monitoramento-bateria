import psutil
import winsound
import time

def monitorar_bateria(percentual_alvo=100):
    try:
        
        while True:
            bateria = psutil.sensors_battery()
            
            if bateria is None:
                time.sleep(120)
                continue
                
            percentual = bateria.percent
            conectado = bateria.power_plugged
            
            # Condição: Bateria atingiu o alvo e conectada na tomada
            if percentual >= percentual_alvo and conectado:
                # Loop de alarme que toca sem parar até desconectar
                while True:
                    # Toca o padrão (3 curtos, 1 longo)
                    for _ in range(3):
                        winsound.Beep(2500, 500)  # Toque curto
                        time.sleep(0.2)
                    winsound.Beep(2500, 2900)  # Toque longo completando 5 segundos
                    
                    # Checa instantaneamente se o usuário tirou da tomada
                    bateria_agora = psutil.sensors_battery()
                    if bateria_agora is not None and not bateria_agora.power_plugged:
                        break # Sai do loop do apito e volta ao monitoramento normal
            else:
                # Aguarda 120 segundos (2 minutos) de forma leve antes de checar novamente
                time.sleep(120)
            
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    # Verifica a cada 2 minutos se a bateria chegou a 100%
    monitorar_bateria(percentual_alvo=100)
