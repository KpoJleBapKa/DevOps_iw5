from flask import Flask, jsonify
import logging
import time
import socket

app = Flask(__name__)
start_time = time.time()
request_count = 0