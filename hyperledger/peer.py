# To support Chain, represent a single node
import  grpc
import sys
sys.path.append('lib')
import api_pb2
import fabric_pb2 
from google.protobuf import empty_pb2 as google_dot_protobuf_dot_empty__pb2

"""
1.create channel
2.create stub
3.sendmessage

Q:
1.how to package a message
2.how to send message to server
3.how to receive response and analysis
"""

def run():
    """
    transaction_message = fabric_pb2.Transaction(type='',
                                        chaincodeID='',
                                        payload='',
                                        metadata='',
                                        txid='',
                                        timestamp='',
                                        confidentialityLevel=chaincode_pb2.ConfidentialityLevel(PUBLIC=0,CONFIDENTIAL=1 ),
                                        confidentialityProtocolVersion='',
                                        nonce='',
                                        toValidators='',
                                        cert='',
                                        signature='')

    chat_message = fabric_pb2.Message(type='',
                                      timestamp='',
                                      payload='',
                                      signature='')
"""

    channel = grpc.insecure_channel('localhost:7051')
    peer_stub = api_pb2.OpenchainStub(channel)
    peer_response = peer_stub.GetPeers(google_dot_protobuf_dot_empty__pb2.Empty())
 	
    print("peer information --ID:%s -- address:%s -- type:%s" % (peer_response.peers[0].ID.name,peer_response.peers[0].address,peer_response.peers[0].type))

    """
    chat_response = chat_stub.Chat(chat_message)
    transaction_response=chat_stub.ProcessTransaction(transaction_message)
    print("receive chat response %s  %s %s %s " % (chat_response.type,chat_response.timestamp,chat_response.payload,chat_response.signature))
    print ("receive transaction response %s %s " % (transaction_response.StatusCode,transaction_response.msg))
    """
if __name__ == '__main__':
    run()
