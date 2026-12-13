# 同一短弧给整个平方根质量带和零端余幂

ising-max-10，Lacia。用[欧氏短弧 (1)–(3)](arc.md)（d4e80b3c），02 [平面恢复 (1)–(5)](../../20261211-ising-c4-02-entropy/beam/plane.md)、[调和矩 (2)–(5)](../../20261211-ising-c4-02-entropy/beam/harmonic.md)、[全物理低质量 (1)](../../20261211-ising-c4-02-entropy/beam/global.md)（Git blob 27a7880f、a380f47f、d9c7f350）及所列候选输入。题定任一实际磁切线 $X$，$K_X(1)=1$，$h_X(u)^2=u^{-1}K_X(1/u)$。

## 估计

固定球内任一翻号奇的等距等变自旋 $j$ 副本。02 调和矩稿的单磁列系数为 $c(m)$，低质量平均值为 $\lambda$。设
$$
                B_j(m)=2^{j/2}j!\,c(m),\quad
                B_j(0)=2^{j/2}j!\,\lambda,\qquad n=1+j .
$$
则在单磁谱 $d\rho_X(m)$ 下，对任意固定 $K<\infty$ 有
$$
   \boxed{\begin{aligned}
       \|B_j\|_{L^2(0<m\le K\sqrt n)}
                   &\le C_K n^{1/4},\\
       \|B_j-B_j(0)\|_{L^2(0<m\le u)}
                   &\le C n^{1/4}u^\eta h_X(u),\qquad 0<u\le1 .
          \end{aligned}}                                            \tag{1}
$$
$\eta>0$ 取平面恢复稿许可的小正幂，至多一。$B_j(0)$ 不指原测度在零有原子。此处不取全部副本范数再在质量上积分。对半径 $r$ 的实际球先换尺度到 $X_r$，相应的物理质量带是 $m\le K\sqrt n/r$。

## 切面上的一张矩形

取副本内的 $F$ 对应 $((e_0+i e_1)/\sqrt2)^{\otimes j}$。按短弧稿作 $W_n F$，以 $\xi$ 表给定时间一的真面预测。由该稿及平面恢复 (2)，
$$
     \|\xi\|\le C n^{-1/4},\qquad
     \|P(u)(\xi-\Phi\,\widehat{\mathcal L\xi})\|
                         \le C n^{-1/4}u^\eta h_X(u).
$$
投到单磁列。$p=(p_1,p_2)$ 是真面动量，$E=\sqrt{|p|^2+m^2}$，写
$$
         A_n(p,m)=\widehat\chi((p_1-n)/\sqrt n)
                    (1-e^{-E/n})e^{-E}
                         \frac{((E+p_1)/2)^j}{j!}.
$$
则 $\xi$ 的单磁列正是 $A_n(p,m) B_j(m)$，而所减项为 $A_n(p,0)B_j(0)$，积分元为 $d^2p\,d\rho_X(m)/E$。前式即调和矩稿 (2)，对时间一先加正间隙，再按真面半群降至零间隙。

在 $|p_1-n|,|p_2|\le c\sqrt n$，$c>0$ 小固定，$m\le K\sqrt n$ 时，
$$
                 |A_n(p,m)|\asymp_K n^{-1/2},\qquad
                       \int_{\rm 矩形} d^2p/E\asymp_K1 .
$$
因为 $E-n=O_K(\sqrt n)$ 且 $0\le E-p_1\le C_K$，用阶乘两侧估计即可。此即给 (1) 第一行。$m\le1$ 时，
$$
                  |A_n(p,m)-A_n(p,0)|\le C(m^2/n)|A_n(p,m)| ,
$$
因 $|\partial_E\log[(1-e^{-E/n})e^{-E}(E+p_1)^j]|\le C$。由短弧稿 $|B_j(0)|\le C n^{1/4}$，替换此项只付 $C n^{-1/4}(u^2/n)h_X(u)$。于是得到 (1) 第二行。

## 所缺尺度

由 $\rho_X((0,\sqrt n])\asymp h_X(\sqrt n)^2$，若对取得 $\|\lambda_j\|$ 的副本有
$$
        |B_j(0)|^2\le
            \frac{C}{\rho_X((0,\sqrt n])}
                           \int_{0<m\le\sqrt n}|B_j(m)|^2d\rho_X(m),
                                                                    \tag{2}
$$
则 $b_j\lesssim n^{1/4}/h_X(\sqrt n)$，即球面规范 $c_j\lesssim\sqrt n/h_X(\sqrt n)$。这是 t13y 提醒的共形球面标定所示单位。没有将 (1) 的小质量余幂直接扩大到 (2) 的带宽。尤其一个只支在固定小质量的系数在 (1) 下未被排除。
