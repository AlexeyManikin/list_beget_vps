FROM python:3.13.5

# prepare environment
ENV DEBIAN_FRONTEND="noninteractive"
ENV APT_GET_INSTALL="apt-get install --no-install-recommends -qq -y"
ENV APT_GET_UPDATE="apt-get update -qq"
ENV APT_GET_UPGRADE="apt-get dist-upgrade -qq -y"
ENV APT_GET_CLEAN="apt-get clean"

# dist-upgrade
RUN $APT_GET_UPDATE && $APT_GET_UPGRADE

# install base utils
RUN $APT_GET_INSTALL \
    curl \
    wget \
    gnupg2 \
    xz-utils \
    unzip \
    cron \
    default-mysql-client \
    s3cmd \
    bgpdump \
    iputils-ping \
    bc \
    nmap \
    aria2 \
    vim

## need for developing
#RUN $APT_GET_INSTALL openssh-server && mkdir /root/.ssh;
#
#ADD docker/runner/config/sshd_config /etc/ssh/sshd_config
#ADD docker/runner/config/authorized_keys /root/.ssh/authorized_keys

RUN $APT_GET_CLEAN

# copy code
WORKDIR /home/beget
COPY app/ ./

# copy requirements
COPY docker/runner/requirements.txt ./
RUN pip install --upgrade pip &&  pip install --no-cache-dir -r requirements.txt

ADD --chmod=755 docker/runner/init.sh /sbin/startup.sh
CMD ["/sbin/startup.sh"]