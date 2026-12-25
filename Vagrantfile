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

  config.vm.provision "shell", privileged: false, inline: <<-SHELL
    set -euo pipefail
    export DEBIAN_FRONTEND=noninteractive

    sudo apt-get update
    sudo apt-get install -y \
      ca-certificates \
      curl \
      git \
      python3 \
      python3-pip \
      python3-venv

    python3 -m venv "$HOME/.venv-quantum"
    "$HOME/.venv-quantum/bin/python" -m pip install --upgrade pip
    "$HOME/.venv-quantum/bin/python" -m pip install \
      "matplotlib==3.11.2" \
      "pylatexenc==2.11" \
      "qiskit==2.6.3" \
      "qiskit-aer==0.18.4" \
      "qiskit-ibm-runtime==0.53.0"

    if ! grep -qxF 'source "$HOME/.venv-quantum/bin/activate"' "$HOME/.bashrc"; then
      echo 'source "$HOME/.venv-quantum/bin/activate"' >> "$HOME/.bashrc"
    fi

    echo "Python: $(python3 --version)"
    "$HOME/.venv-quantum/bin/python" -m pip list | grep -E '^(qiskit|qiskit-aer|qiskit-ibm-runtime|matplotlib|pylatexenc) '
  SHELL

  config.vm.post_up_message = <<-MSG
    ft-quantum VM is ready.

    Connect to it with:
      vagrant ssh

    Then work from the synced repository:
      cd /vagrant
      python --version
  MSG
end
