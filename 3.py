from pywebio import webio
from pywebio.input import input, FLOAT
from pywebio.output import put_text,put_markdown
from pywebio.session import run_json,set_env
from pywebio.platform.flask import webio_view 
import math
from flask_migrate import flask 
app=flask('taha')
def bmi_calculator():
    set_env(titel='BMI CALCULATOR')
    put_markdown('#BMI CALCULATOR')
    put_text('BODY MASS INDEX')
    heifht=input('entrer votre taille en metre',type=FLOAT)
    weight=input('entrer votre poids en kg',type=FLOAT)
    bmi_calculator=weight/(heifht*heifht)
    put_text('votre bmi est:+str(math.ceil(bmi.calculator))')
ew(bmi_calculator,route_name='/')
ew,output=['text','markdonw']
ewio.srart_server(flask_view,port=8080)