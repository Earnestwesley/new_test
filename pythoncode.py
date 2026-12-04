python3 -c "import socket;s=socket.socket();s.connect(('10.10.10.10',4444));print('Connected');s.close()"


python -c "import socket;s=socket.socket();s.bind(('0.0.0.0',4444));s.listen(1);print('Listening on 4444');c,a=s.accept();print('Connected from',a);c.close();s.close()"
