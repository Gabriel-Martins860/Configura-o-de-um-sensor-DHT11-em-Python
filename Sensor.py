import machine
import utime
form dht import DHT11

#pelo o que eu entendi tem que configurar um `pino de dados`
pin = machine.Pin(28, machine.Pin.OUT, machine.Pin.PULL_DOWN)
#esses machjine.algo entendi suas funcoes aqui, e sim tudo aqui e necessario
#o sensor precisa de pelo menos 1s de delay, vai ter que instalar o utime para o dlay
#o machine e o dht para ler tudo de boa(pelo o que eu entendi e claro)
sensor = DHT11(pin)

while True:
    try:
        sensor.measure()
        #isso faz o sensor medir, meio que um comando direto para isso
        temperatura = sensor.temperature()
        #variavel aberta para ter um inicio
        umidade = sensor.humidity()
        #mais outra variavel do mesmo jeito
        print(f`Temperatura: {temperatura} em Celcius, Umidade: {umidade}%`)
    except Exception as e:
        print(f`Erro: {e}`)
    utime.sleep(5)
    #Aqui faz o Dalay de 5s, e bastante mas pelo menios garante que vai ler tudo certinho