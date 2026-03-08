import sys
from anytree import Node, RenderTree
from teminalColours import *
from scapy.all import *

# traceroute function
#   use icmp with an incrementing ttl
# map lan:
#   traceroute all devices in lan
#
# convert all data to xml format to be intepreted by tkinter python
INTERFACE, LOCAL_IP, ROUTER_IP = conf.route.route("8.8.8.8");
conf.verb = 0;

#ai made these two functions for me :(
def listsToTree(*lists:list[str])->Node:
    """root:Node=list[0];
    for list in lists:
        for i in list:
            if """
    root = Node("root");
    for lst in lists:
        node = root;
        for item in lst:
            found = next((c for c in node.children if c.name == item), None);
            node = found if found else Node(item, parent=node);
    return root;
def printTree(root):
    for pre, _, node in RenderTree(root):
        print(pre + str(node.name));


def traceroute(sourceIP=LOCAL_IP,destination=ROUTER_IP, verbose=False, dns:bool=False)->list[str]:
    """
    ping returns:\n 
    list of traceroute
    """
    ttlCount:int=0;
    routeToDest:list[str]=[];
    reply = sr1(IP(dst=destination,src=sourceIP,ttl=1)/ICMP(), timeout=3);

    if verbose : print(reply.summary(),"\n");
    if verbose : print(reply.src);

    while True:
        try:
            routeToDest.append(reply.src);
            if verbose : print(reply.src);
            if reply.src==destination:break
        except:
            sys.stderr.write(f"Tracroute: {YELLOW}IP not found, {destination}{RESET}\n");
            sys.stderr.flush();
            break;
        ttlCount+=1;
        reply = sr1(IP(dst=destination,src=sourceIP,ttl=ttlCount)/ICMP(), timeout=3);
    
    """while reply.src != destination:
        if verbose : print(reply.src);
        routeToDest.append(reply.src);
        ttlCount+=1;
        reply = sr1(IP(dst=destination,src=sourceIP,ttl=ttlCount)/ICMP(), timeout=3);"""
    return routeToDest;




def main(argc:int,argv:list[str])->None:
    #print(traceroute(destination="8.8.8.8"));
    #print(traceroute(destination="140.18.26.120"));
    tracerouteslist=[
        traceroute(destination="8.8.8.8"),
        traceroute(destination="140.18.26.120"),
        traceroute(destination="172.64.155.209"),
        traceroute(destination="162.159.138.232"),
        traceroute(destination="128.116.51.3")
    ]
    printTree( listsToTree(tracerouteslist) );
    
    return None;

if (__name__=="__main__"):main(len(sys.argv),sys.argv);