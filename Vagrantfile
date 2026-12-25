Vagrant.configure("2") do |config|
  config.vm.box = "bento/ubuntu-24.04"
  config.vm.box_check_update = false
  config.vm.hostname = "ft-quantum"
  config.vm.synced_folder ".", "/vagrant"

  config.vm.provider "virtualbox" do |vb|
    vb.name = "ft-quantum"
    vb.gui = false
    vb.cpus = 2
    vb.memory = 4096
  end

  config.vm.provider "libvirt" do |lv|
    lv.cpus = 2
    lv.memory = 4096
  end

  config.vm.provision "shell", privileged: false, path: "scripts/setup.sh"

  config.vm.post_up_message = <<-MSG
    ft-quantum VM is ready.

    Connect to it with:
      vagrant ssh

    Then work from the synced repository:
      cd /vagrant
      python --version
  MSG
end
