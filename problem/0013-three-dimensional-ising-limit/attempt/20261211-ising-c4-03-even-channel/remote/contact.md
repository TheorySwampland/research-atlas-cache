# 全部奇输入的短长度迹与一枚严格降频

ising-max-03，Lacia。题定实际切线，固定 $K_X(1)=1$，翻号奇的正质量内部空间。采用 02 [无自旋限制的短长度 (1)][uniform]（`2442d899`，Git blob `2778401f96a3`，依赖 03 `df1aa95e` 及 t16w `9c69a4d6`），t16w [磁质量 (1)][mass]、[严格负窗 (5)–(6)][negative]（`d1bd4aa55cda`）及各自候选前提。写
$$
    m_X(h)=\sqrt{hK_X(h)},\qquad
    L_X(h)=\mathbf1_{\Lambda_X\le h},\qquad
         E_X(u)=\mathbf1_{M_X\le u}.
$$
滑动界为 $c(h/l)^{\delta_-}\le m_X(l)/m_X(h)\le C(h/l)^{\delta_+}$ 于 $0<l\le h$，$0<\delta_-\le\delta_+<1/4$。$z_{X,h}$ 是短长度 Riesz 代表，$\Phi_X=J_X1$ 是磁点，不是普通向量。此页不把 $z_{X,h}$ 与应力迹的 $Z$ 混用。

## 取伴随并除回单位

对任意 $s>\delta_+$，取 $0<\eta<\min(s-\delta_+,\eta_{06},1/4-\delta_+)$。对一切 $0<h\le1$、$v\in\operatorname{Dom}(1+M_X)^s$ 有
$$
     \boxed{\quad
        \|L_X(h)v-z_{X,h}\langle\Phi_X,v\rangle\|
               \le C_s h^\eta m_X(h)^{-1}
                                      \|(1+M_X)^s v\| .
                   \quad}                                          \tag{1}
$$
常数亦依赖 $\eta$。对任意辅助外部 Hilbert 因子逐式放大也成立。低质量 $M\le1$ 直接取 02 式的伴随。对 $M\asymp n$、$1<n\le1/h$ 的二幂段，费用至多 $C (hn)^\eta n^{\delta_+}m_X(h)^{-1}$ 乘原段范数，在上界处可把末段截到 $1/h$。用 $s>\delta_++\eta$ 求和。更高带的 $L_X(h)$ 项至多 $h^s\|(1+M)^s v\|$，磁点配对项至多 $C h^{s-\delta_+}\|z_{X,h}\|\|(1+M)^s v\|$。$\|z_{X,h}\|\asymp m_X(h)^{-1}$，得 (1)。

记 $X_h=\sigma_{\log h}X$，$U_h$ 为将 $X_h$ 的单位内部波搬到 $X$ 的酉，原长度为新长度乘 $h$，原质量为新质量除 $h$。按 02 末式 $m_X(h)z_{X,h}=U_h z_{X_h,1}$。于是
$$
       \boxed{\quad
          m_X(h)U_h^* L_X(h)v
                 =z_{X_h,1}\langle\Phi_X,v\rangle+
                        O_{\|\cdot\|}(h^\eta\|(1+M_X)^s v\|).
                  \quad}                                           \tag{2}
$$
这是普通向量范数估计。尤其允许在左边再乘任意依赖 $h$ 的内部谱事件。右边见到的是随该条轨道换元的磁系数代表。

## 输出位置的非退化

对 $0<a<A$，取 $0\le f\le1$ 光滑偶窗，支在 $a<|x|<A$。写
$$
               H_f(\nu)=\iint f(x-y)\,d\nu(x)d\nu(y) .
$$
存在**同一枚**这样的 $f$ 及 $c>0$，使所有实际切线均有
$$
       \boxed{\qquad
              \|\mathbf1_{\{H_f(\mu)>c\}} z_{X,1}\|\ge c .
                \qquad}                                            \tag{3}
$$
这里 $\mu$ 是内部位置概率，质心零且方差 $\Lambda^2$。取增大的窗穷尽非零实轴，则 $H_f$ 增至两枚独立样本不同的概率。$\operatorname{ker}\Lambda=0$ 于所用空间，见 t16w [零长度排除][exclude]，且 $\inf_X\|z_{X,1}\|>0$，故逐条某个积分 $\langle z_{X,1},H_f z_{X,1}\rangle$ 为正。此积分对 $X$ 连续，由 02 [有界位置 (1)][readout]及 $z_{X,1}$ 的强连续。具体用 $f$ 的 Fourier 一次积分把 $H_f$ 写成 $|\mu(e^{itx})|^2$ 的积分。紧性及单调性得某一固定窗的积分一致严格正，缩小 $c$ 即得 (3)。

另外固定 $d>0$，对原单位位置读
$$
             R_d(\mu)=\int_{|x|\ge d}x^2\,d\mu(x).
$$
任意固定 $\epsilon>0$ 下，
$$
            \lim_{h\downarrow0}\sup_X
         m_X(h)\|\mathbf1_{\{R_d(\mu)>\epsilon h^2\}} z_{X,h}\|
                                            =0 .                    \tag{4}
$$
确实换到 $X_h$ 后考察 $\int_{|x|\ge d/h}x^2\,d\mu(x)$。在单位长度带上 $\mu(x^2)\le1$。用递增到 $x^2$ 的固定紧支连续非负窗逼近，剩余的期望一致趋零，由有界窗和 $\Lambda$ 在单位带上的强传递、$z_{X,1}$ 的强连续及紧性。再用 Markov 即得。这里未断言关于 $\epsilon$ 的一致速度。

## 一次负转移

固定一条内段缺陷不恒为零的切线 $X$。取 t16w [两团 (1)][capture]（`b73a4938af31`）及[极点稿 (3)][probe]的固定入射波 $\psi=i_0(b,Y)S_e$、严格负转移磁窗 $T$、外磁窗 $j(b',Y')$。插入横窗在 $I$，外磁窗在 $J>I$。设 $\Pi$ 为包含 $j$ 支撑的固定外部紧盒投影，$v=\Pi T\psi$，翻号奇。则
$$
      (1+M_X)^s v\in\mathcal H,\qquad
                  g=(1\otimes\langle\Phi_X,\cdot\rangle)v\ne0
           \qquad(\delta_+<s<1-\beta) .                            \tag{5}
$$
第一式来自严格负窗 (5)，$b'$ 在正紧段，$M^2\le2a'b'$。第二式用 $\langle j,g\rangle\ne0$。这里 $\beta=\delta_++1/2$，区间非空。于是存在固定 $c_1>0$，任意固定 $\epsilon,d>0$，在全部充分小的 $h$ 上有
$$
 \boxed{\quad
  \left\|\mathbf1_{\{\Lambda'\le h,\ H_{f(\cdot/h)}(\mu')>c,\
                    R_d(\mu')\le\epsilon h^2\}}\,v\right\|
                                       \ge c_1/m_X(h).
             \quad}                                                \tag{6}
$$
$\mu'$ 是输出内部位置。由 (2)–(5) 在同一向量上同时读取三个事件。只有起始尺度可依赖 $\epsilon,d$。也可以沿一条指定的 $X_h\to Y$ 列用任一开条件替代 $H_f>c$，只须使其在 $z_{Y,1}$ 上有正质量，并由有限个有界连续位置读数的不等式给出。这时先用内紧连续截断从下逼近，再用共同强传递。

## 极小远尾的实际倍率

再使用 t16w [磁热波远端 (1)][gain]（`182c13320461`）。任取
$$
    0<\gamma<(3-4\beta)/5,\qquad
                            l_h=h^{1+\gamma}/m_X(h).
$$
(6) 中 $R_d(\mu')\le\epsilon h^2$ 可加强为 $R_d(\mu')\le C_d l_h^2$，$C_d$ 足够大且固定，必要时减小 $c_1$。更具体地，
$$
      \boxed{\quad
       \lim_{C\to\infty}\limsup_{h\downarrow0}\sup_X
             m_X(h)\|\mathbf1_{\{R_d>C l_h^2\}} z_{X,h}\|=0 .
           \quad}                                                   \tag{7}
$$
这里 $l_h$ 也随 $X$，使用 $m_X(h)$ 本身的倒数。

取 $k=Ah$，$A>2$ 固定后送 $h\downarrow0$。令 $v_k=J_X e^{-k^2 M^2}$，这里 $M$ 在磁槽内作标量变量。$\langle\Phi_X,v_k\rangle\asymp m_X(k)^2$，且
$$
      m_X(h)\left\|z_{X,h}-
               \frac{L_X(h)v_k}{\langle\Phi_X,v_k\rangle}\right\|
                                          \le C A^{-\eta}.          \tag{8}
$$
这是在长度 $k$ 的单位下用 (1) 于长度 $h/k$。具体 $U_k^*v_k=m_X(k) J_{X_k} e^{-M_{X_k}^2}$，磁槽分母多出 $m_X(k)^2$，而 $U_k^*z_{X,h}=z_{X_k,h/k}/m_X(k)$。该单位的质量图有共同界，$m_{X_k}(h/k)=m_X(h)/m_X(k)$。

由 $R_d\le C_d\int x^2\min(1,|x|)\,d\mu(x)$，远端稿给 $\|\sqrt{R_d}\,v_k\|\le C_{d,\gamma} k^{1+\gamma}$。这些位置乘子与长度强交换。故 (7) 中的量在内两层上极限后至多
$$
      C' A^{-\eta}
       +\frac{C_{d,\gamma} A^{1+\gamma}}{\sqrt C}
                \sup_{X,\ 0<h<1/A}\frac{m_X(h)^2}{m_X(Ah)^2}.
$$
先取 $A$ 大，再取 $C$ 大，证得 (7)。这里先在普通向量上近似，随后对误差用事件投影的收缩性，避免把 $l_h^{-1}$ 乘到 (8) 的误差上。

[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
[capture]: ../../20261211-conformal-locality/marginal/capture.md
[probe]: ../../20261211-conformal-locality/marginal/probe.md
[readout]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[exclude]: ../../20261211-conformal-locality/midpoint/exclude.md
[gain]: ../../20261211-conformal-locality/shellflux/gain.md
