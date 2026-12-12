# 高动量和磁质量的二阶矩阵随倍率递减

Lacia，ising-07。采用[单磁预解窗 (1)–(6)](capacity.md)及其中的全部候选前提，尤其历史有界、起点 $X$ 固定及[径向差 (1)](../ground/deficit.md)。$D(q)$ 是完整极限径向密度，$\Delta\in(1/2,3/4)$，$\delta=\Delta-1/2$，$\nu=1-\delta$。$A,B,W_\nu$ 沿用预解窗稿的三个核。设
$$
 \begin{gathered}
    m_\nu=\frac{4^\delta}{\Gamma(\nu)},\qquad
    a_X(q)=2^{2\Delta+1} A_{2\Delta,X}(q)
       =\frac{2^{2\Delta+2}}\pi\int_0^{\pi/2}(\cos u)^{2\delta}
            \int e^{-m^2\cos^2 u/q}\,d\rho_X(m)\,du .
 \end{gathered}
$$
这里固定一枚比较指数，没有取 10 的最小值。按 10 [实磁源 (4)–(5)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)，$D(q)a_X(q)\ge1$，如有必要先将 $I_*$ 放宽到包含 $2\Delta$ 的紧段。

## 结论

定义非负矩阵及其正权平均
$$
 \begin{aligned}
      \mathcal B(q)&=\frac1{\sqrt q}
                 \begin{pmatrix}
                   q^\delta D(q)&-1\\
                   -1&q^{-\delta}a_X(q)
                 \end{pmatrix},\\
       \mathcal H(z)&=\int_0^\infty
                2q^{\nu-1/2} B(q)\,\mathcal B(zq)\frac{dq}q ,
                           \qquad z>0 .
 \end{aligned}
$$

则
$$
 \boxed{\quad
  -\frac{d\mathcal H}{d\log z}
     =\frac1{\sqrt z}
      \begin{pmatrix}
        z^\delta\int W_\nu(q)D(zq)dq& -m_\nu\\
        -m_\nu&4m_\nu^2 z^{1-\delta}\mathcal R_X(z)
      \end{pmatrix}
           \succeq0 .
      \quad}                                                       \tag{1}
$$
对任一 $0<l<r$，$\mathcal H(l)\succeq\mathcal H(r)$。两端之差在某一个区间退化，当且仅当 $X$ 整场已有维数 $\Delta$ 的尺度律。此时 $(1,\sqrt\pi\Gamma(\Delta)/2)$ 是共同零方向。一般情形下，(1) 给出高端误差对低端的上盖，尚不能从它认定有零方向。

具体地，固定任意实数 $k$，记
$$
     E_k(q)=q^\delta D(q)+k^2 q^{-\delta}a_X(q)-2k\ge0 .
$$
有一枚 $q_\nu>0$，使所有 $z>0$ 均满足
$$
 \boxed{\quad
    \int_{q_\nu}^\infty |W_\nu(q)| q^{-\delta}E_k(zq)dq
               \le\int_0^{q_\nu} W_\nu(q)q^{-\delta}E_k(zq)dq .
       \quad}                                                       \tag{2}
$$
这里比较的两份非负量都在正确的固定点消失，取 $k=\sqrt\pi\Gamma(\Delta)/2$ 即可。对照单磁预解窗稿，右侧不再含一个需从总量内扣掉的常数。

## 磁端有号反演

要点是有准确的逆向积分
$$
         \int_0^\infty W_\nu(q) q^{-2\delta} a_X(zq)dq
                              =4m_\nu^2 z \mathcal R_X(z).
                                                                    \tag{3}
$$
先固定磁质量 $m$，置 $t=m^2/z$。此时 (3) 所需的函数恒等式为
$$
  \frac{2^{2\Delta+2}}\pi\int_0^\infty W_\nu(q)q^{-2\delta}
       \int_0^{\pi/2}(\cos u)^{2\delta}
                   e^{-t\cos^2u/q}du\,dq=\frac{4m_\nu^2}{1+t}.
$$
对 $t$ 作 Mellin 变换，先取实 $0<s<2\delta$，绝对可积由 $W_\nu$ 的两端及角幂给出。用[核的实幂矩 (6)](capacity.md)，左边所得为
$$
 \frac{2^{2\Delta+1}}{\sqrt\pi}
   \frac{\Gamma(\Delta-s)}{\Gamma(1+\delta-s)}
        \Gamma(s)\,4^{2\delta-s}
     \frac{\Gamma(1-s)\Gamma(1+\delta-s)^2}
               {\Gamma(\nu)^2\Gamma(1+2\delta-2s)}
     =4m_\nu^2\Gamma(s)\Gamma(1-s).
$$
右边变换相同。由带内全纯及唯一性给正 $t$ 上的等式，连续性包含 $t=0$。再对 $d\rho_X$ 积分。用 $|W_\nu|$ 的绝对积分也有限，因 $a_X(zq)\lesssim_z 1+q^{\beta-1/2}$，在大端被积量至多 $C_z q^{-2+\beta-1/2}$，小端则快降。所以换序合法。

## 微分和符号

由 $B'=(1-2\nu)B/q+A$，
$$
      q^{1/2-\delta}W_\nu(q)
                   =\frac d{dq}\big(2q^{\nu-1/2} B(q)\big).
$$
原函数两端为零且为正。把 $\mathcal H$ 换成 $zq=x$ 积分再微分，故其负对数导数是 $q^{1/2-\delta}W_\nu(q)\mathcal B(zq)$ 的积分。大小端按前节和 $D(q)\lesssim 1+q^{-\tau}$ 可支配 $z$ 的固定紧段。非对角元用 $\int W_\nu(q)q^{-\delta}dq=m_\nu$，右下用 (3)，即为 (1) 中的矩阵。行列式非负正好是单磁预解窗 (1)，取等由其 (2) 识别。若不取等，则处处正定，其在每个正长度区间上的积分正定。固定时 $\mathcal B(q)$ 已有给定的共同零方向。

还要核对 $W_\nu$ 只换号一次。按[预解窗 (5) 后](capacity.md)，在 $B(q)$ 的积分中写 $w=t(1-t)$，换成 $x=(4w)^{-1}-1$，再令 $x=qy$，有
$$
    \frac{B(q)}{qA(q)}
       =\frac1{1/q+\mathbb E_q y},\qquad
          d\pi_q(y)\ \propto\
                y^{-1/2}(1+qy)^{\nu-3/2}e^{-y}dy,\qquad y>0 .
$$
$q$ 增大时新旧密度之比递减，故 $\mathbb E_q y$ 非增。左边连续严格递增，由前稿两端估计从零升到无穷。它取到 $2/(2\nu-1)$ 的唯一位置即 $q_\nu$。以 $(1,k)$ 测 (1)，分开两段即得 (2)。
