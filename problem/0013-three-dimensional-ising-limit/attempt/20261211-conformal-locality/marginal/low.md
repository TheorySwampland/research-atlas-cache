# 单磁波调制后的低质量部分

Lacia。三维最近邻临界自由态，$X$ 遍历实际磁切线。采用[反向速度 (1)、(2)、(6)](carrier.md)和[中心小窗 (3)](center.md)的候选前提。仍记 $G(l)=\mu(l)$，$A_q=G(e^{iqx})$，$h_X(s)=\sqrt{K_X(1/s)/s}$，$E_L=\mathbf1_{M\le L}$。以下只限输入为单磁，**输出不截静止自旋或重数**。

## 统一界

存在共同 $d>0$。固定整数 $j\ge1$，$s,L>0$，$|q|\ge\max(s,L)$，有
$$
     \boxed{\quad
       \|E_L A_q V_{s,j}\|\le C_j h_X(s)
                    \left(\frac{\max(s,L)}{|q|}\right)^d ,
       \qquad V_{s,j}=J_X[(1+n^2/s^2)^{-j}] .
        \quad}                                                     \tag{1}
$$
这里 $n$ 是输入磁质量。常数与正负横频无关。和[首项的幂衰减](decay.md)相比，此处不取低质量的首项极限。并未控制 $M\asymp|q|$ 的带。

## 低带上的导数

先限 $s=1,\ j\ge2,\ 1\le L\le q$，写 $v=V_{1,j}$，$\Delta=q/L$，只需 $\Delta$ 充分大。取实偶 Schwartz 测试 $l$，$l(0)=1$，其 Fourier 支撑如反向速度稿。令 $H=\Delta^{1/8}$，$l_H(x)=l(x/H)$。因为 $p(x^2)=\Lambda^2$，有
$$
             \|G(e^{iqx}(1-l_H))v\|
                       \le C H^{-2}\|\Lambda^2 v\|
                       \le C H^{-2}.                              \tag{2}
$$
末项可由单磁余弦支撑和有理窗的指数尾，或 02 [预解 (1)][magnetic] 得到。

看 $F(t)=E_L G(e^{itx}l_H)v$，$|t-q|\le \Delta^{1/8}$。在 $|S|\le t\sqrt\Delta$ 上，
$$
       |B_t|=\frac{2M |S|}{M^2+t^2}\le 4\Delta^{-1/2}.
$$
故反向速度 (6) 取 $\epsilon=1/8$，给此部分 $\|F'(t)\|\lesssim\Delta^{-1/2}+t^{-3/8}\sqrt H$。其余部分直接对 $xl_H$ 用该稿 (2)，导数的范数至多 $CH e^{-c\sqrt\Delta}$。这里求导的对象是整个 $F$，分带只作用在已求出的导数上。代入 $H$ 得到
$$
                      \|F'(t)\|\le C\Delta^{-1/4}.                \tag{3}
$$

## 合并外窗

令 $k$ 是 $(-1,1)$ 中光滑概率核，$W=\Delta^{1/8}$。用 (3) 及 $p$ 的 Jensen 不等式，
$$
 \begin{aligned}
    \|F(q)\|&\le C\Delta^{-1/8}
                   +\left\|\int k(t)F(q+Wt)dt\right\|,\\
    \left\|\int k(t)F(q+Wt)dt\right\|^2
            &\le C\langle v,G(|\widehat k(Wx)|^2)v\rangle
                         \le C W^{-\nu}.
 \end{aligned}                                                      \tag{4}
$$
最后一步在 $|x|\le 1/W$ 上用中心小窗 (3)，其外以 $\widehat k$ 的快降按二幂求和。式 (2)–(4) 给出所需的正幂。

由这些界，可对全部 $j\ge2$ 取 $0<d<\min(1/8,\nu/16)$。

换单位到 $\sigma_{-\log s}X$，将阈值 $L/s$ 必要时提高至一，得 (1) 的 $j\ge2$ 情形。负频取横反射。最后由
$$
          V_{s,1}=\int_s^\infty 2s^2 t^{-3} V_{t,2}\,dt
$$
及 $h_X(t)/h_X(s)\le C(t/s)^{\delta_+}$，在 $t\le |q|$ 用已证界并把右侧额外损失限于 $(t/s)^d$，在尾部用收缩性。因 $\delta_++d<2$，仍有 (1)。

[magnetic]: ../../20261211-ising-c4-02-entropy/pencil/magnetic.md
