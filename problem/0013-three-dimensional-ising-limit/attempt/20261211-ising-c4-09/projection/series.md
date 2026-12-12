# 局部归一磁荷有界时的两项级数

Lacia，ising-max-09。候选。接[完整磁荷 (2)、(6)](high.md)（2794524d）、[同步 (1)–(4) 订正版](sync.md)及[逐层积分 (1)–(5)](integral.md)（177f976e）、[互逆 (2)](resistance.md)（2366f238）。只需中央处的两场读数在充分大半径满足下列上盖，不用每个位置的全体上盖。

## 口径

用同一原测度、固定孔与连续外截断，记号同同步稿，取 $s_i=2^i s_0$，$i\ge0$，$s_0$ 充分大。设两场各自有
$$
                        \sup_{s\ge s_0} g_s J_s\le B .             \tag{1}
$$
例如完整磁荷 (6) 的固定平台情形。单场省略场标，定义
$$
     a_i=g_{s_i}H_{s_i},\qquad b_i=g_{s_i}N_{s_i},\qquad
                      S_n=1+\sum_{0\le i\le n}a_i .
$$
这里 $b_i$ 为数，$H_s=D_b J(m_s)$ 仍用同一固定中央方向 $b$。有
$$
 \boxed{\begin{aligned}
    & S_n\asymp 1/d_{s_n},\qquad
                          b_n\asymp a_n/S_n^2,\\
    & Q^*=Q\quad\Longleftrightarrow\quad
                         \sum_{i\ge0} a_i=\infty,\\
    & Q^*=Q\quad\Longrightarrow\quad
                         \sum_{i\ge n} b_i\asymp d_{s_n}.
 \end{aligned}}                                                     \tag{2}
$$
两场 $S_n$ 在所有 $n$ 上双向可比。在 (2) 第二行的发散情形，两场的 $b_i$ 尾和也双向可比。没有从和的比较直接推出各项之比有上盖。

## 低荷段也要计入

用逐层积分稿的可比单位 $\gamma$，令 $x=\log(1/\gamma)$，并写 $a=\gamma H$，$b'=\gamma N$，$T=\gamma J$。下文用 $d_s=Q^*-Q_s$，与表示微分的 $d$ 区分。各量的 Stieltjes 读法按同步稿。由 (1) 及逐层积分 (4)，
$$
  d a=-a\,dx+a\,d\log H,\qquad
         a\,d\log H\lesssim a\,\gamma\,dJ\asymp d(1/d_s).
$$
最后一步由同步订正版 (1) 的微分证明及本页 (1) 的上盖。积分给 $\int^{x(s_n)}_{x(s_0)}a\,dx\lesssim1/d_{s_n}$，端点 $a_n$ 也由互逆 (2) 的 $Y_{s_n} d_{s_n}\lesssim1$ 控制。反向用同步 (1) 每圈右边至多 $C a_i$，再用固定倍率变动下的双向可比性。$N/H\asymp d_s^2$ 给出 $b_n$ 式。第二行立即成立。末行也可直接由 $\sum_{i\ge n}(S_i-S_{i-1})/S_i^2$ 求和，因为相邻 $S$ 的比有界。端点 $n=0$ 取 $S_{-1}=1$。

## 两场的各项及读数

由同步订正版 (3)–(4)、连续外截断 (4) 和 (1)，每个大半径同时有
$$
           H_W\lesssim H_Z,\qquad N_W\lesssim N_Z,\qquad
                         I_W\lesssim I_Z .                         \tag{3}
$$
同式也适用于沿某列半径两侧 $gJ$ 有界，不要求全段。若在一个区间中 $a_{Z,i}\ge\epsilon S_{Z,i}$ 处处成立，$\epsilon>0$ 固定，则除去固定枚起始层，$a_{W,i}\gtrsim_\epsilon a_{Z,i}$。确实 $S_Z$ 每步至少增长 $(1-\epsilon)^{-1}$ 倍，故有固定 $k=k(\epsilon)$ 使 $S_{W,i-k}\le S_{W,i}/2$。比较这 $k$ 枚相邻项即可。此时在该短开头之后 $a_{U,i}\asymp S_{U,i}$，$b_{U,i}\asymp d_{U,s_i}$，两场的 $g_{s_i} I_U(s_i)$ 也都有固定正下盖。

反之，若 $a_{Z,i}/S_{Z,i}$ 沿所有大 $i$ 趋零，则两场的 $S_n$ 都只有次指数增长，且 $g_{s_i} I_U(s_i)\to0$。由 (2) 及互逆 (2)，两场 $b_i$ 同时满足
$$
                  \frac{b_i}{d_{s_i}}\longrightarrow0 .
$$
在发散情形下，任何固定倍率段都只占其起点剩余尾和的消失比例。若 $c(m)<\infty$，则 $a_{U,i}\to\infty$，由逐层积分 (1)。这最后一项并不足以排除次指数增长。
