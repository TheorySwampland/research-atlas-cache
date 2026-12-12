# 根比共振的局部密度与变差

取[两团碰合稿][profile]的实际切线与候选前提，记 $K=K_X(R),\ \tau=\sqrt K$。记 $\rho_R=\rho_{X;f,g_R}$，$A=\int f,\ B=\int g$。沿用 $f,g$ 各自的正根高度 $\alpha_i,\beta_j$ 及磁权重 $a_i,b_j$，$\sum a_i=A,\sum b_j=B$。这里直接研究反向谱的局部测度，允许未截断的根比稠密。

## 结论

固定 $c>0$。对每对 $\beta_j=c\alpha_i$，定
$$
    m_{ij}=a_i+c b_j,\qquad d_{ij}=\beta_j\sqrt{c a_i b_j},\qquad
    F_d(s)=\frac{|s|}{\sqrt{s^2-d^2}}\,\mathbf1_{\{|s|>d\}}-1 .
$$
分式只在指标集内计算。对 $d=0$ 令 $F_0=0$。在每个有界 $s$ 区间上，按总变差有
$$
   \boxed{\quad
       \frac{1}{\tau}(u\mapsto (u-c)/\tau)_*\rho_R
          \ \longrightarrow\
       \left[A+cB+\sum_{\beta_j=c\alpha_i}
                                  m_{ij}F_{d_{ij}}(s)\right]ds .
       \quad}                                                        \tag{1}
$$
正负两条外侧与中心缺口的积分分别为
$$
        \int (F_d)_+\,ds=\int (F_d)_-\,ds=2d .
$$
每个固定比值每枚根至多参与一对。$d_{ij}$ 一致有界，因 $\alpha_i a_i,\beta_j b_j$ 均有硬荷上盖，故 (1) 的级数在全实轴绝对 $L^1$ 收敛。若有多对重合比，式 (1) 的正、负部分须先求和再取绝对值。若改用 $\delta_R\to0$，$\tau/\delta_R\to r\ge0$ 有限，(1) 中分母和坐标都换成 $\delta_R$，右侧 $d_{ij}$ 换成 $r d_{ij}$。

## 双实变量的标量版本

令 $M(v)=E\exp(iX(v))$，$H(v)=\mathcal L_X(\sin X(v))$，
$$
      v=-f/x+g_R/y,\qquad u=x/y,\qquad \xi=\sqrt{xy}.
$$
由[二维坐标 (1)][chart]在固定 $\xi$ 上取根的留数，或直接用[反向谱 (3)][split]，有
$$
       d\rho_R=(x/y)_*
                  \left[\frac{2u}y |H(v)|\,\delta_0(M(v))\,dx\,dy\right].
                                                                     \tag{2}
$$
这里 $\delta_0(M(v))\,dx\,dy$ 为在实零曲线上用弧长除以 $|\nabla_{x,y}M(v)|$ 得到的测度。沿固定 $\xi$ 的 $u$ 方向，$M$ 的导数与 $H$ 异号且均非零，由[远端严格性][remote]。于是 $\delta_0(M)$ 版与矩阵版的留数绝对值一致。以下有限剂量内只用 (2)。

写 $m(x)=M(f/x),\ h(x)=H(f/x),\ n(y)=M(g/y),\ k(y)=H(g/y)$。按[碰合稿 (3)][profile]换符号，在正象限任意固定紧矩形内连同任意固定阶导数有
$$
       M(v)=m(x)n(y)+\tau^2 h(x)k(y)+o(\tau^2),\qquad
       H(v)=-h(x)n(y)+m(x)k(y)+O(\tau^2).
                                                                     \tag{3}
$$
实变量求导用复邻域上的一致上盖与 Cauchy。固定光滑紧支权 $\chi(x,y)$，先将 (2) 乘这一权再推前。独立版本是在 (3) 只保留 $m n$ 及 $-h n+m k$，将两组直线分别积分，不在交点使用 $\delta_0(m n)$。

## 单根与双根

紧支内只需检查比值线 $x=c y$ 与独立根的有限个交点。无根的紧段上没有贡献。单根情形例如 $m(x_0)=0,\ n(y_0)\ne0$，由 (3) 得一张局部图 $x=x_0+O_{C^1}(\tau^2)$，沿图 $x/y$ 的导数在该点附近不为零，故推前密度一致趋向独立版本。对水平线同理。对应的独立密度在 $u=c$ 处分别为 $\chi(x_0,y_0)a_i$ 和 $\chi(x_0,y_0)c b_j$。可由 (2) 和
$$
            (m/h)'(1/\alpha_i)=2/a_i,\qquad
            (n/k)'(1/\beta_j)=2/b_j
$$
直接核对，见[磁权重 (1)][weight]。

现设 $x_0=1/\alpha_i,\ y_0=1/\beta_j,\ \beta_j=c\alpha_i$，略去下标写 $\alpha,\beta,a,b$。$h,k$ 在小邻域不为零。置
$$
     D=m/h,\qquad E=(n/k)/L_R,\qquad
     L_R=\frac{M(v)-m n}{\tau^2 h k}.
$$
由 (3)，$L_R\to1$ 连同任意固定阶导数成立。因此这是统一光滑坐标，$D=E=0$ 仍在原点 $(x_0,y_0)$，且
$$
   \begin{aligned}
       M(v)/(h k)&=L_R(DE+\tau^2),\\
       H(v)/(h k)&=D-L_R E+O(\tau^2),\\
       x&=x_0+(a/2)D+O(D^2),\qquad
       y=y_0+(b/2+o_R(1))E+O(E^2).
   \end{aligned}                                                     \tag{4}
$$
$y$ 的一次系数误差在邻域内一致，可依赖 $D$。在根曲线上 $DE=-\tau^2$，故 $D,E$ 异号。缩小固定邻域即得
$$
                   |x/y-c|\asymp |D|+|E| .
$$
所以只读 $|u-c|\le M_0\tau$ 时，写 $D=\tau z,\ E=-\tau/z$，所需 $|z|$ 在一个固定正紧区间内。

沿该曲线换元，$\delta_0(DE+\tau^2)\,dD\,dE$ 化为 $dz/|z|$。因此 (2) 除 $\tau$ 的局部权和横坐标分别趋于
$$
       \chi(x_0,y_0)\frac{c\beta a b}{2}\,(1+z^{-2})\,dz,\qquad
       s=\frac{\beta a}2\,z+\frac{c\beta b}{2z}.                     \tag{5}
$$
权系数按一致收敛，横坐标按 $C^2$ 收敛。推前在总变差下也收敛。事实上可先去掉极限映射有限个临界点的任意小邻域，付出的总质量任意小。在其余有限区间上，极限导数有正的绝对值下界，换元密度各自 $L^1$ 收敛，包括移动端点。先取一个稍大的 $z$ 紧集使其外部对所读窗口无贡献即可。

写 $l=\beta a/2,\ n_0=c\beta b/2$。映射 $lz+n_0/z$ 的像为 $|s|\ge2\sqrt{l n_0}=d_{ij}$。每一侧两逆支有根差 $\sqrt{s^2-4l n_0}/l$ 的绝对值；对倒数 $1/z$ 同理将 $l$ 换成 $n_0$。故 (5) 的推前为
$$
           \chi(x_0,y_0)(a+cb)\,
                    \frac{|s|\mathbf1_{\{|s|>d_{ij}\}}}
                                   {\sqrt{s^2-d_{ij}^2}}\,ds .
$$
独立两线的对应和在这坐标下趋于 $\chi(x_0,y_0)(a+cb)\,ds$，相减即为 (1) 的单对项。

若以 $\delta_R$ 代 $\tau$ 且 $r>0$，只需再作一个趋于固定非零倍数的线性换元，$L^1$ 收敛仍然成立。若 $r=0$，在 (4) 的根曲线上先去掉 $|D|,|E|\le\epsilon\delta_R$，其总质量除 $\delta_R$ 至多 $C\epsilon$。确实分成 $|D|\ge|E|$ 及反面，第一片积分权由 $C\,dD$ 控制，另一片用 $dE$。余下在 $|D|\ge\epsilon\delta_R$ 或 $|E|\ge\epsilon\delta_R$ 上分片，分别用 $D/\delta_R$ 或 $E/\delta_R$ 作坐标，横坐标及权一致趋向直线版，前者的导数亦然。最后送 $\epsilon\downarrow0$ 即可。

## 高剂量端

还须在缩小区间上控制所有高根。以下写 $\delta=\delta_R$，只需 $\tau/\delta$ 有界。在[反向表示 (3)][split]内用 $t=1/\xi$ 记剂量，取 $w=\sqrt c e^{i\theta}$，$\theta=\pi/2-\delta$。对 $|u-c|\le M_0\delta$，
$$
       \Re\frac{(1+u)w}{w^2+u}
               =\frac{(1+u)(c+u)\Re w}{|w^2+u|^2}
                       \ge C_{c,M_0}/\delta .
$$
由正性，(1) 左侧在 $|s|\le M_0$ 由 $t>T$ 贡献的质量至多
$$
    C_{c,M_0}\int_T^\infty
              \Re Q\big(t(wg_R+w^{-1}f)\big)\,\frac{dt}{t^2}
                       \le C'_{c,M_0}(T^{-1}+\delta).                \tag{6}
$$
末步由[两团酉块 (5)][scatter]，在该稿选角度单位为 $\max(\tau,\delta)$，另作固定剂量换元即可。独立版同理。低剂量端在此比值带内无根，由 (3) 的原点附近版本，或由固定二阶矩和特征函数在小频率处的正下盖。取剂量光滑截断，另把 $u$ 截到 $c$ 的固定正紧邻域，即回到前述 $\chi$。先送 $R\to\infty$，再送 $T\to\infty$，由 (6) 及根权的绝对可和性得到 (1)。

## 实区间读数

特别地，对任何 $L>0$，
$$
   \boxed{\quad
       \lim_{R\to\infty}
        \frac{\rho_R([c-L\tau,c+L\tau])}{2L\tau}
        = A+c B-
             \sum_{\beta_j=c\alpha_i}m_{ij}
              \left(1-\sqrt{(1-d_{ij}^2/L^2)_+}\right).
       \quad}                                                        \tag{7}
$$
若 $g=f$ 且 $c=1$，右侧为
$$
              2\sum_i a_i\sqrt{(1-\alpha_i^2 a_i^2/L^2)_+}.
$$
相同尺度的 Poisson 平均见[两团碰合稿 (1)][profile]，该处权为全实轴上的 Poisson 核，本页 (7) 使用区间。对不同 $X,Y$ 取[根比分离 (4)][resonance]的两窗和 $c=c_X$，各用自身 $\tau$ 取平均，左侧在 $X$ 严格低于 $A+c B$，在 $Y$ 趋于 $A+c B$。这里是实际切线的可区分性，未证明在原格上的跨格宽选择。

[profile]: ../sector/profile.md
[chart]: chart.md
[split]: ../sector/split.md
[remote]: ../../../20261211-scale-rigidity/zero/remote.md
[weight]: ../sector/satellite.md
[scatter]: ../sector/scatter.md
[resonance]: ../sector/resonance.md
