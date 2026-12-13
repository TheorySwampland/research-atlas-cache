# 二乘二铁磁管在任意正耦合都反转三段比较

ising-max-10，Lacia。对[轴上三段 (1)](axial.md)（75232679）的原格类比作反测。参考 t17z [三乘三铁磁管 (1)](../../20261212-ising-trace-ward/tube.md)（Git blob 9c6e3f79），该稿在强竖键下考察两种联合传递相对于独立样本的比。本页考察**同一系统的三只端标比**，只留四柱，横纵键可完全相等。全篇手算有限矩阵。不属于题定全空间临界模型。

## 一对端标的选择

取 $\{0,1\}^2\times\mathbb Z$ 自由管，每层四条横键强度 $K>0$，各竖键 $J>0$，都已含逆温。层中四点为一个双键镜轨道，用[方程稿](pin.md)（32770e14）的 $Z_{ab}$。记 $H=Z_{00}Z_{11}=Z_{10}Z_{01}$，只在三比一图样非零。对 $s>t>0$ 两层，记
$$
   W_a(s,t)=E[H(0)Z_a(s)Z_{a+(1,1)}(t)],\qquad
       R(s,t)=\frac{W_{00}(s,t)+W_{10}(s,t)}
                      {W_{11}(s,t)+W_{01}(s,t)} .
$$
下标在两位二元群中相加。这就是[端标 (3)](odds.md)（fb25f82b）在此管中将第二位的一放近端或远端的两份权之比，无需格距极限。两横轴对称，$W_{10}=W_{01}$。则
$$
       \boxed{\quad
          \lim_{\min(u-s,s-t)\to\infty}
                     \frac{R(u,s)R(s,t)}{R(u,t)}>1 .
                    \quad}                                         \tag{1}
$$
$t\ge1$ 任意变化，允许 $s-t=o(t)$ 和 $u/s\to\infty$。这反转三段稿所需方向。不能仅凭两张键镜、沿公共轴正转移和均匀最近邻铁磁键得到该类比较。

## 奇块与系数

每种纯色 $a$ 有两枚图样，横权依 $00,10,01,11$ 顺序为
$$
                     w_a=A,1,1,A^{-1},\qquad A=e^{4K}.
$$
其余八枚三比一图样组成 $F$，横权一。记 $w(\sigma)$ 为横权，$\epsilon=e^{-2J}$。转移矩阵
$$
     T_{\sigma\tau}=\sqrt{w(\sigma) w(\tau)}
                           \epsilon^{\operatorname{dist}(\sigma,\tau)}
$$
以 Hamming 距离计，正定且逐项严格正。令最大特征值 $\lambda$、正单位向量 $v$，其每份 $F$ 图样分量为 $v_F$，每份纯色 $a$ 分量为 $v_a$。转成可逆链 $P_{\sigma\tau}=T_{\sigma\tau}v_\tau/(\lambda v_\sigma)$，平稳概率 $v^2$。整体翻号偶、两镜各奇的子空间仅有 $H$ 一维，见四点二次 Walsh 基中的两条对角线之差，故 $PH=\theta H$，$\theta>0$。

奇块 $a$ 取 $Z_a$ 分别限于 $F$ 及纯色 $a$ 为基，两向量普通计数平方范数均为二。一次与三次 Walsh 字各一维，故这是整个块。写 $z=2\epsilon/(1+\epsilon^2)$。$T$ 在此块为 $(1-\epsilon^4)$ 倍的
$$
                  B_w=\begin{pmatrix}1&z\sqrt w\\
                               z\sqrt w&w\end{pmatrix},\qquad w=w_a .
$$
确实 $F$ 内相反图样相距四，其它六枚均距二并成正负对。每枚 $F$ 到纯色正负对距离一和三，且近者与本图样的 $Z_a$ 同号，故非对角项为 $2(\epsilon-\epsilon^3)\sqrt w$。令 $k=s-t$，
$$
       f_w(k)=(1,0)B_w^k(1,x_w)^{\mathsf T},\qquad x_w=v_a/v_F .
$$
在 $F$ 上 $H Z_{a+(1,1)}=Z_a/4$，其它位置 $H=0$。按可逆性 $W_a$ 先取 $\theta^t$，余为 $E_{v^2}[H Z_{a+(1,1)}P^k Z_a]$。故 $W_a$ 等于共同正系数乘 $f_w(k)$，
$$
                  R(s,t)=\frac{f_A(k)+f_1(k)}{f_1(k)+f_{1/A}(k)} . \tag{2}
$$

设 $B_w$ 两根为 $\rho_w>\rho'_w>0$，$\rho_w$ 对 $w$ 严格递增。写
$$
        f_w(k)=c_w\rho_w^k+(1-c_w)(\rho'_w)^k,
         \qquad c_w=\frac{1+z\sqrt w x_w-\rho'_w}{\rho_w-\rho'_w}>0.
$$
(1) 左侧即 $c_A/c_1$。下证 $c_A>1>c_1$。

## 由平凡块决定符号

置 $d=(1-\epsilon^2)^2,\ l=\epsilon(1+\epsilon^2),\
 m=1+6\epsilon^2+\epsilon^4,\ S=\sum_a\sqrt{w_a} v_a$。正向量的方程为
$$
        (\lambda-m)v_F=lS,\qquad
      (\lambda-d w_a)v_a=\sqrt{w_a}\,(4l v_F+2\epsilon^2 S).
$$
第一行枚举每种正负纯色。第二行从纯色走向八枚 $F$ 中，四枚距一、四枚距三；走向其它纯色均距二。用 $4l^2/(2\epsilon^2)-m=d$ 得
$$
        L=\lambda/d>A,\qquad
                   x_w=z\sqrt w\,\frac{L+1}{L-w}.
$$
写 $M=L+L^{-1},\ N=A+A^{-1}>2$。将 $x_w$ 代回第一行，
$$
     \frac{2(1-z^2)}{z^2}
         = \frac{d}{2\epsilon^2}
         =\sum_w \frac{L(1+w)}{(L-1)(L-w)}
         =\frac4{M-2}+\frac{N+2}{M-N},                            \tag{3}
$$
中间按 $A,1,1,1/A$ 求和。右端在 $M>N$ 严格下降。第二项严格大于第一项，故
$$
                    2<(1-z^2)M-2z^2<N .
$$
最后 $c_w>1$ 当且仅当 $1+z\sqrt{w} x_w>\rho_w$，等价于
$z\sqrt w x_w^2+(1-w)x_w-z\sqrt w>0$。代入 $x_w$，同号量为
$$
          z^2w(L+1)^2-(L-w)(wL-1)
             =wL\big[w+w^{-1}-(1-z^2)M+2z^2\big].
$$
于是 $c_A>1>c_1$，证 (1)。这个反测对任意公共正强度均适用，包括数值上取全格临界耦合。管的长向是有限截面产生的指数衰减；全空间磁臂和全旋转几何在这里缺失。
