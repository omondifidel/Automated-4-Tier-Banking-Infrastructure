Vagrant.configure("2") do |config|

  # 1. THE WEB TIER (CentOS 9) - The "Face"
  config.vm.define "web_srv" do |web|
    web.vm.box = "generic/centos9s"
    web.vm.network "private_network", ip: "192.168.56.10"
    web.vm.network "forwarded_port", guest: 80, host: 8080
    web.vm.hostname = "web-srv"
    web.vm.provider "virtualbox" do |vb|
      vb.memory = "600"
    end
    # Provisioning: Install Apache (httpd)
    web.vm.provision "shell", inline: <<-SHELL
      yum install -y httpd
      systemctl enable httpd
      systemctl start httpd
    SHELL
  end

  # 2. THE APP TIER (Ubuntu 22.04) - The "Brain"
  config.vm.define "app_srv" do |app|
    app.vm.box = "ubuntu/jammy64"
    app.vm.network "private_network", ip: "192.168.56.20"
    app.vm.hostname = "app-srv"
    app.vm.provider "virtualbox" do |vb|
      vb.memory = "600"
    end
    app.vm.provision "shell", inline: "apt-get update && apt-get install -y python3-pip"
  end

  # 3. THE MESSAGING TIER (Ubuntu 22.04) - The "Messenger"
  config.vm.define "msg_srv" do |msg|
    msg.vm.box = "ubuntu/jammy64"
    msg.vm.network "private_network", ip: "192.168.56.30"
    msg.vm.hostname = "msg-srv"
    msg.vm.provider "virtualbox" do |vb|
      vb.memory = "512" # Messaging needs less RAM
    end
    # Install RabbitMQ for message queuing
    msg.vm.provision "shell", inline: "apt-get update && apt-get install -y rabbitmq-server"
  end

  # 4. THE DATA TIER (Ubuntu 22.04) - The "Vault"
  config.vm.define "db_srv" do |db|
    db.vm.box = "ubuntu/jammy64"
    db.vm.network "private_network", ip: "192.168.56.40"
    db.vm.hostname = "db-srv"
    db.vm.provider "virtualbox" do |vb|
      vb.memory = "600"
    end
    db.vm.provision "shell", inline: "apt-get update && apt-get install -y postgresql"
  end

  # SYNCED FOLDER: Share your project code with all machines
  config.vm.synced_folder "./src", "/home/vagrant/skybank"

end