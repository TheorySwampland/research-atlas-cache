# 一份带边余量同时控制二点和长度算子

采用[角平均 (1)–(5)](average.md)的全部记号与候选输入，特别是[弱极限 (1)](residue.md)的上盖。取任意这样的弱极限 $Z$，$b_*\ne0$，令
$$
 H=\mathcal H_d(X),\qquad w=w_{d,\sqrt2},\qquad
 G=\frac{H\|Z\|^2}{A_d |b_*|^2}-1,\qquad
 E_S=I F_S-\frac{H}{b_*} C_S .
$$
$G\ge0$。下述误差估计不需 $G$ 小，常数对 $d$ 在首谱的共同紧段中一致。归一为 $K_X(1)=1$。先由[角平均 (3)–(4)](average.md)精确得到
$$
 \int_0^\infty w(S)\|E_S\|^2\,dS=A_d H G,\qquad
      \langle I F_S,E_S\rangle=\|I F_S\|^2-H n_d(S).                \tag{1}
$$

## 各尺度的磁幂误差

令 $D=R\partial_R$。对每一固定 $j\ge0$ 有
$$
 \boxed{\quad
    |D^j[R^d K_X(R)-1]|
        \le C_j\sqrt G
        \begin{cases}
           R^{-1/2-\beta},&0<R\le1,\\
           R^{d-\alpha},&1\le R .
        \end{cases}
       \quad}                                                       \tag{2}
$$
这里 $\alpha,\beta$ 是磁滑动下、上幂。右边在远离一的尺度容许放大，特别不声称 $G$ 小给全轴的统一相对误差。

确实，记 $F(R)=R^dK_X(R)-H$，
$$
      B(R)=\frac2\pi\int_0^{\pi/2} F(R\cos u)\,du,\qquad
      B(2T)=(2T)^d\int_0^\infty w_{d,T}(S)
                                    \langle I F_S,E_S\rangle\,dS .
$$
第二式由 (1) 和角平均稿 (4)。$T$ 的任意固定阶对数导数作用在 $(2T)^d w_{d,T}$ 上，绝对值至多常数乘原核。因此 Cauchy 给
$$
 \begin{aligned}
   |D^j B(2T)|^2
     &\le C_j G T^{2d}\int_0^\infty
              \frac{w_{d,T}(S)^2}{w(S)}\|I F_S\|^2\,dS\\
     &\le C'_j G\,T^d
           \max\{1,(\sqrt2/T)^{2d+1}\}[B(2T)+H].
 \end{aligned}
$$
末行用两权的比值上盖及角平均稿 (4)，也给微分换序的局部支配。由滑动幂，方括号在 $T\le1$ 至多 $C T^{d-2\beta}$，在 $T\ge1$ 至多 $C T^{d-2\alpha}$。后一段可分用 $K_X(x)\le C(x^{-2\alpha}+x^{-2\beta})$，两份角积分都收敛。故 $B$ 已有 (2) 右端的界。

将 $B(\sqrt x)$ 写成 $F(\sqrt y)/\sqrt y$ 的 Abel 积分除以 $\pi$，再积一次得
$$
   R\int_0^1 B(R\sqrt v)\frac{dv}{\sqrt{1-v}}
                  =2\int_0^R F(r)\,dr .
$$
这里 $d-2\beta>-1$。对 $R$ 微分并再作 $j$ 次对数导数，
$$
    2D^j F(R)=\int_0^1 (D^j B+D^{j+1}B)(R\sqrt v)
                                               \frac{dv}{\sqrt{1-v}} .
$$
因 $(1/2+\beta)/2<1$，原点端仍可积，所以 $F$ 也有同一上盖。取 $R=1$ 得 $|H-1|\le C\sqrt G$，证 (2)。

## 带长度权的向量误差

$f$ 取实偶 Schwartz 长度窗。定义
$$
     L_d f=-\int_0^\infty f'(S)\, I F_S\,dS,\qquad
     T f=-\frac{H}{b_*}\int_0^\infty f'(S)\, C_S\,dS .
$$
$T f$ 即 $(H/b_*)f(\Lambda)C$，包括长度零的原子。对每个 $q\ge0$，
$$
 \boxed{\quad
   \|\Lambda^q (L_d f-T f)\|
      \le \sqrt{A_d H G}\left(\int_0^\infty
                     S^{2q}|f'(S)|^2\,\frac{dS}{w(S)}\right)^{1/2}.
      \quad}                                                        \tag{3}
$$
原因是 (1) 中每一 $E_S$ 的长度都支撑于 $[0,S]$，在相应图范数中用 Cauchy 即得。两份积分分别也按此法用角平均稿 (4) 存在，$w(S)\asymp S$ 于零端而 $f'(0)=0$。没有在真实质量谱上假设参考 Hankel 变换等距。

令 $\mathcal L_d=-\partial_m^2-(d-2)m^{-1}\partial_m$。将 $F_S(m)$ 按长度上端微分，幂级数给
$$
       \mathcal L_d\,\partial_S F_S(m)= S^2\partial_S F_S(m).
$$
于是若 $\Phi_f(m)=-\int_0^\infty f'(S)F_S(m)\,dS$，则 $L_d f=I\Phi_f$，$\mathcal L_d\Phi_f=\Phi_{S^2f}$。逐项微分恒等式只在固定 $m,S$ 用，随后在 $S$ 上分部积分，换序可用角平均稿 (2) 的余弦表示及其固定次 $m$ 导数的多项式界。$F_S(0)=O(S^{d-1})$ 于零端。对 $T$ 有精确的长度乘法，故 (3) 给
$$
 \boxed{\quad
     \|\Lambda^2 I\Phi_f-I\mathcal L_d\Phi_f\|
      \le \sqrt{A_d H G}
           \left(\|S^2 f'/\sqrt w\|_2+
                      \|(S^2 f)'/\sqrt w\|_2\right).
       \quad}                                                       \tag{4}
$$
例如 $f(S)=e^{-aS^2/2}$ 时 $\Phi_f(m)=a^{-(d-1)/2}e^{-m^2/(2a)}$，由角平均稿 (2) 的级数积分。于是任一固定高斯磁波的真实长度平方偏离参考微分算子的范数，都给 $G$ 的可检验下盖。这包括离开单磁空间的部分。

## 回到原来的带边检验

在[单边判据 (2)](bound.md)的抽列上若 $b_*\ne0$，则
$$
       \liminf \left(\frac{\mathcal D_Y(s)}{|b(Y)|^2}-1\right)
                    \ge G .
$$
所以起始 $X$ 上 (2) 或 (4) 左端若有一项离零，沿该列便有定量的严格代价。这里只用弱下半连续。尚无迫使代价为零的反向上盖。
