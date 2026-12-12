# 伴随定向压缩的全角极限与存留判据

ising-max-03，Lacia。2026-12-12 UTC。采用[两份低角 (1)–(6)](row.md)的题定模型、逆权物理直积分和全部候选前提。用 $p$ 表零质量全部次数、全部普通角 Riesz 向量闭张成 $\mathcal H\subset P_1\mathcal L$ 的投影，$\mathcal L$ 是逆权物理直积分。$T_t^*=p U_t^*\mathscr U_t^*|_{\mathcal H}$。第一轴的方向及推进号照前稿。本页不要求预先知道 Taylor 系数随次数的增长。

## 递减正算子

固定 $m\in\mathbb Z$，$l\ge|m|$。在 $\mathcal H_m$ 上置
$$
       D_{m,l}=\frac{c_{|m|}^2}{c_l^2} B_{m,l} B_{m,l}^*,
       \qquad
       D_m=\mathrm{s}\!-\!\lim_{l\to\infty} D_{m,l} .
$$
$D_{m,l}$ 中第二行号可取 $-l$，因反射在两者间酉。前稿 (2) 的收缩及复合律给
$$
  \boxed{\quad
    0\le D_{m,l+1}\le D_{m,l}\le I,\qquad
    D_m=\frac{c_{|m|}^2}{c_{|n|}^2}
                    B_{m,n}D_n B_{m,n}^*
                             \quad(|n|\ge |m|).
       \quad}                                                       \tag{1}
$$
不使用与 $P$ 同时对角化。极限存在由单调有界，$D_m$ 不代表推进速度。

令 $\mathcal F$ 为 $e^{-iu\xi}$ 号的 Fourier 变换，积分用 $du/(2\pi)$，输出测度 $d\xi$。对 $v\in\mathcal H_m$ 置
$$
    G_{m,v}(u)=e^{2im\arctan(u/2)}(1+u^2/4)^{d-1}
                         S_{\log(1+u^2/4)}^*v,\qquad
                  C_d=\Gamma(1-d)/\Gamma(d) .
$$
有**有限测度弱收敛，包括总质量**
$$
 \boxed{\quad
    \sum_{n\in\mathbb Z}\|\Pi_n T_t^* v\|^2\,\delta_{n e^{-t}}
         \ \Longrightarrow\
      \frac{C_d}{c_{|m|}^2}|\xi|^{2\delta}
           \big\|D_m^{1/2}\mathcal F G_{m,v}(\xi)\big\|^2\,d\xi .
     \quad}                                                         \tag{2}
$$
若改变相位约定则按相应反射读取。在前稿的约定下 $K^*$ 的相位为 $e^{-in\theta+im\phi_t(\theta)}$。特别非零存留等价于
$$
 \boxed{\quad
    \lim_{t\to\infty}\|T_t^*v\|>0
       \quad\Longleftrightarrow\quad
       \exists s\ge0,\quad D_m^{1/2}S_s^*v\ne0 .
       \quad}                                                       \tag{3}
$$
该行中存在这样的输入当且仅当 $D_m\ne0$。从 $D_0\ne0$ 可推每一行有存留，不反用这一句。对一般行混合，(2) 不能逐行平方相加，因 $T_t^*$ 不与转动对易。

## 紧段极限

取 $u=e^t\theta$，在 $|u|\le\pi e^t$ 内写
$$
    G_{t,m,v}(u)= e^{im\phi_t(e^{-t}u)}
         h_t(e^{-t}u)^{1-d} S_{-\log h_t(e^{-t}u)}^* v ,
$$
其它处补零。由 [低角 (6)](row.md) 的推导及 $S_s^*$ 强连续，
$$
 \|G_{t,m,v}(u)\|
       \le C_\delta(1+|m|)^{2\delta}\|v\|(1+|u|)^{\delta-1},
       \qquad G_{t,m,v}\longrightarrow G_{m,v}
                            \quad\text{于 }L^2(du/(2\pi)).
$$
其中 $2\delta<1$ 已够。按等宽 $e^{-t}$ 格，在 $[ne^{-t},(n+1)e^{-t})$ 上置
$$
       g_t(\xi)=\int e^{-in e^{-t}u}G_{t,m,v}(u)\,\frac{du}{2\pi}.
$$
则 $g_t\to\mathcal F G_{m,v}$ 于 $L^2(d\xi)$。确实取任一整轴输入，先截到上述 $u$ 带再作阶梯运算，由 Parseval 其算子范数至多一。对固定紧支光滑有限秩函数，积分的快降与频率网变细给二次收敛。用稠密性及输入的二次收敛即可。这里没有在一般 Fourier 边值上逐点取样。

对 $|n|\ge|m|$，在第 $n$ 格内有
$$
       \|\Pi_n T_t^* v\|^2
          =e^{-2dt}\frac{c_{|n|}^2}{c_{|m|}^2}
                    \|D_{m,|n|}^{1/2}g_t(\xi)\|^2 .
$$
因 $1-2d=-2\delta$，$c_l^2/l^{2\delta}\to C_d$，在 $\xi$ 离零正距的紧段上，除以格宽后系数收敛到 (2) 所示的标量权。由 (1) 的强极限、共同上盖和 $g_t$ 的二次收敛即得紧段收敛。亦可对任意有界紧段直接作有界收敛，零点为零测集，$|n|<|m|$ 部分用前稿 (1)。尤其没有未定的原点质量。

## 高频无损失

$J_{\rm lab}$ 为普通空间转动生成元。因 $p$ 与转动对易，对任意 $A$ 有
$$
      \|\mathbf1_{|J_{\rm lab}|>Ae^t} T_t^*v\|
       \le \|\mathbf1_{|J_{\rm lab}|>Ae^t}U_t^* v\| .              \tag{4}
$$
用了 $\mathscr U_t$ 与 Lorentz 群对易。右侧给的谱律有弱极限。令 $J_0$ 表转动李代数元，$\mathcal B_t$ 表相应的第一轴推进，则 $e^{-t}\operatorname{Ad}_{\mathcal B_t}J_0$ 在李代数中收敛到一枚零旋转元。事实上在转动与另一空间轴的推进构成的平面上，该伴随变换的矩阵元就是 $\cosh t,\pm\sinh t$。代入任一固定实参数的群指数，以物理表示的强连续性得特征函数收敛，极限在零连续。故右侧在先取 $t$ 上极限再送 $A\to\infty$ 时为零。这给紧性并证完 (2)。尤其临界权的 Fourier 可积性是**结论**，没有用导数域预设。

由 (2)，总质量为零等价于 $D_m^{1/2}G_{m,v}=0$ 几乎处处。其连续代表在所有 $u$ 都为零，且 $\log(1+u^2/4)$ 覆盖非负轴，故得 (3)。

## 零行的直接检验

记 $e_{j,m}$ 为前稿原规范，$F_m(j)=(j+m)!(j-m)!$。给 $v\in\mathcal H_0$，
$$
  \langle v,D_0v\rangle=
     \lim_{l\to\infty}\frac1{c_l^2}
      \sup_{\rm finite}
       \frac{\big|\sum_{j\ge l} t_j F_0(j)\langle v,e_{j,0}\rangle\big|^2}
            {\|\sum_{j\ge l} t_j F_l(j)e_{j,l}\|^2} .               \tag{5}
$$
分母为零的组合忽略，式子直接来自 $B_{0,l}^*$ 的范数。必须同时取整份有限和。若 $(e_{j,0})$ 的高次尾闭张成交为零，则 $D_0=0$，因为 $D_{0,l}$ 的像在第 $l$ 份尾闭张成内。只用次数 $l$ 本身的读数得下界，不是等号。

以上是与 t16w 讨论 [全角 (1)](../../20261211-conformal-locality/disk/allangle.md) 后对伴随压缩的计算。没有在此给 $D_0$ 正下界、排除 $B_j$ 发散或推出完整 C。
