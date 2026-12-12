# 二点分布邻域的必要质量

沿用[半圆稿 (1)–(5)](arc.md)及其候选输入。把两横窗稿中的幂估计换回实际磁二点，再把接触波限制在靠近二点分布的谱上。所得界在每条实际切线分别成立。不使用径向联络和静止自旋的额外假设，也无需证明真实角谱本身有二点分布原子。

同期 02 的[两原子邻域 (1)](../../20261211-ising-c4-02-entropy/isolate/tube.md)及[点态下界 (1)–(2)](../../20261211-ising-c4-02-entropy/isolate/density.md)独立得到相同的 $4\beta-2$ 次幂与 $K_X$ 检验，还给更细的单点邻域倒数平均，用的是未归一的概率距离。本页用单位方差的角坐标，另给磁权概率下的 $4d-2$ 次幂。

## 判据

在内部位置与长度共同谱上，每个 $\lambda=\Lambda>0$ 处令 $\rho$ 是将内部位置 $x$ 除以 $\lambda$ 后的概率，均值零、方差一。记
$$
       \rho_t=(1-t)\delta_{-\sqrt{t/(1-t)}}
                         +t\delta_{\sqrt{(1-t)/t}},\qquad 0<t<1 .
$$
取非空有界开区间 $L\Subset(0,\infty)$ 及 $U\Subset(0,1)$，分别限制长度和右侧权重。写 $W_2$ 为二次 Wasserstein 距离，以 $Z$ 在 $L$ 上的局部向量计算
$$
     m_X(L,U;\epsilon)=
       \left\|\mathbf1_{\Lambda\in L}
              \mathbf1_{\inf_{t\in U}W_2(\rho,\rho_t)<\epsilon} Z
       \right\|^2 .
$$
这是有限量，由 02 的[单纤维接触 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/zero.md)即得。谱事件可以用可数个有理 $t$ 表示，$W_2$ 也可由两份一维分位函数的二次距离算出。

若 $X$ 的[线段内段](../light/single.md)缺陷没有恒为零，则对**每个** $L,U$，存在 $c>0$ 使所有小 $\epsilon>0$ 满足
$$
   \boxed{\quad
          m_X(L,U;\epsilon)\ \ge\
             \frac{c}{\epsilon^2 K_X(\epsilon)^2}
                       \ \ge\ c'\epsilon^{4\beta-2}.
         \quad}                                                      \tag{1}
$$
这里 $K_X(1)=1$，$\beta<3/4$，故末项的指数严格小于一。区间和常数都可依赖 $X$。

特别地，若每条实际切线各有一对这样的 $L,U$ 及一列 $\epsilon\downarrow0$ 使 $m_X(L,U;\epsilon)=O(\epsilon)$，则完整 Comparator C 成立。确实 (1) 迫使每条切线的线段内段缺陷恒零，故由[单条稿的等价式](../light/single.md)及[选择稿](../light/selection.md)得出 C。此处也可换成更弱的条件 $\liminf_{\epsilon\downarrow0}\epsilon^2 K_X(\epsilon)^2 m_X(L,U;\epsilon)=0$。尚未证明两种上界。

## 双磁波各频带

令 $N_X(h)=hK_X(h)$，$0<h\le1$。按[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)传至切线，存在 $1/2<\alpha\le\beta<3/4$，使 $0<h\le k$ 时
$$
     c(k/h)^{2\alpha-1}
        \le N_X(h)/N_X(k)\le C(k/h)^{2\beta-1}.
$$
在[两横窗稿 (2)](../shellflux/pair.md)可取
$$
       \|\mathbf1_{D\le R}\zeta_\eta\|
                            \le C N_X(1/R)\|\eta\|_2
                                       \qquad(R\ge1).               \tag{2}
$$
确实该稿正时间段中跨侧配对用的横向卷积核满足
$$
       \int_\mathbb R K_X\big(\sqrt{4h^2+y^2}\big)\,dy
                                     \le C h K_X(h)
$$
由 $2\alpha>1$。两份配对各付此值。另有有界项，可由 $N_X(h)\ge c$ 支付。由同稿推进不变和 $h=1/R$ 的纵向频带下盖，得 (2)。

因此若 $V\in\operatorname{Dom}D,\ 0<\epsilon<1$，则
$$
   |\langle V,\zeta_\eta\rangle|
      \le C N_X(\epsilon)\|\eta\|_2
                           \big(\|V\|+\epsilon\|DV\|\big).           \tag{3}
$$
在 $D\le1/\epsilon$ 用 (2)，在 $D\asymp 2^j/\epsilon$ 则由 (2) 和高频图界多出 $C2^{-j(2-2\beta)}$。此处直接对各段求和，无须损失任意小的幂。

## 定位到两点分布

按[单条稿 (1)](../light/single.md)的解析性，$b_X(r,w)=-\partial_w^2P_X(r,w)$ 在 $r>0,\ 0<w<1$ 上实解析。对 $r$ 的联合解析性也可直接在该稿积分的 $e^{-r^2 l}$ 中取复邻域。变量 $(r,w)\mapsto(r\sqrt{w(1-w)},w)$ 是到 $(0,\infty)\times(0,1)$ 的解析同胚。若 $b_X$ 不恒零，可取一个非零值使 $(r\sqrt{w(1-w)},w)\in L\times U$。在该处以 $y=0,\ z=r,\ Y=rw$ 选充分小的固定开邻域，分别取非负非零光滑紧支 $\eta(y,z),f(Y)$，保证
$$
                \mathcal I_X(f,\eta)\ne0 .
$$
在整个支撑的积上 $w=(Y-y)/(z-y)$ 与 $\sqrt{(Y-y)(z-Y)}$ 留在 $U,L$ 的紧子段。取半圆稿的 $I,J,\theta$，均与 $\epsilon$ 无关。

在 $0<W<1$ 处用半圆稿的谱坐标写
$$
      u=\frac{Y-B}{1-W},\qquad v=\frac BW,\qquad
      V=T-(1-W)u^2-Wv^2
          =p\big((1-\theta)(x-u)^2+\theta(x-v)^2\big)\ge0 .
$$
有
$$
    \Lambda^2=V+W(1-W)(v-u)^2 .
$$
在 $\Lambda\in L,\ W\in U,\ u<v$ 上，
$$
               W_2(\rho,\rho_W)\le 2\sqrt V/\Lambda .                \tag{4}
$$
事实上先把位置 $x$ 以概率 $1-\theta(x),\theta(x)$ 送至 $u,v$，均方代价是 $V$。平移减去 $Y$ 后除以 $\Lambda$，所得两点分布的标准差为 $\sqrt{1-V/\Lambda^2}$。把它缩放至方差一，附加的二次距离至多 $\sqrt V/\Lambda$。三角不等式给 (4)。

取固定光滑截断 $\chi(W,B,Y,T)$，支在 $W\in U,\ \Lambda\in L,\ u<v$ 的紧盒内，在上述两窗、缺口及 (1) 半圆关系所需的紧集上恒一。令 $\psi$ 为零点附近为一的实光滑紧支函数，支撑半径足够小，使
$$
           U_\epsilon=\chi(W,B,Y,T)\,\psi(V/\epsilon^2)
$$
及其一阶导数所在的支撑由 (4) 严格落在定义 $m_X(L,U;\epsilon)$ 的谱事件中。实际取值处 $V\ge0$，可在实轴两侧取光滑 $\psi$。由[半圆替换 (2)](arc.md)有
$$
                    U_\epsilon f(Y)\zeta_\eta=f(Y)\zeta_\eta .        \tag{5}
$$
确实在该替换中 $u=y,\ v=z,\ V=0$，而 $f(Y)$ 非零处 $Y=(1-W)y+Wz$ 给所需的 $W\in U$。在 $W=0,1$ 附近这份 $f$ 已为零。

## 二次型费用

在 $\chi$ 的支撑上，[图估计 (3)](arc.md)中的 $\mathcal G(V)$ 至多 $C V$。具体地，将 $p$ 下的每个位置 $x$ 以速度 $l(x)$ 移动，$V$ 的一阶变化为 $p(l\,d_V)$，其中
$$
  d_V(x)=2\big((1-\theta(x))(x-u)+\theta(x)(x-v)\big)
              +\theta'(x)\big((x-v)^2-(x-u)^2\big).
$$
这是首两个组内均值的最小二次误差，故求导时 $u,v$ 的变化项系数为零。或按 $Y,B,W,T$ 直接求导。由 $|u|+|v|\le C$，$|\theta'|^2\le C\theta(1-\theta)$ 及平方差分解，得 $\mathcal G(V)=p(d_V^2)\le C V$。从而
$$
    \mathcal G(f U_\epsilon)
          \le C_f\epsilon^{-2}\,
                  \mathbf1_{\Lambda\in L,\,
                          \inf_{t\in U}W_2(\rho,\rho_t)<\epsilon}
                    \mathbf1_{Y\in\operatorname{supp} f}.            \tag{6}
$$
固定截断的导数由 $T$ 的紧段上盖即可。这里保留指示函数是为使一次图费用也只计算小邻域的质量。

取实偶 $H$ 如[余弦平台 (5)](arc.md)，且 $H(0)=1$，原像的半径小于 $\inf L$。记 $S=J_\ell H$。由[线段配对 (3)](../shellflux/bridge.md)，
$$
         \mathbf1_{\Lambda\in L}S=-2\mathbf1_{\Lambda\in L}Z,\qquad
         \mathbf1_{\Lambda\in L}M^2 S=0 .
$$
用上述 $\chi$ 的紧支，在 $Y$ 上取固定光滑紧支 $\omega$，在 $\operatorname{supp}f$ 的邻域恒一。令 $V_\epsilon=f(Y) U_\epsilon\omega(Y)S$。在 (3) 型公式中以 $\omega S$ 为输入，
$$
  D^2(\omega S)=(\omega-\omega'')S+\omega M^2 S .
$$
第二项在所测谱带上消失，第一项只读 $Z$ 在同一带的读数。结合 (6)，积分 $Y$ 只付固定费用，得到
$$
      \|V_\epsilon\|^2+\epsilon^2\|DV_\epsilon\|^2
                                      \le C\,m_X(L,U;\epsilon).
$$
按 (5) 和余弦平台，$\langle V_\epsilon,\zeta_\eta\rangle=-\mathcal I_X(f,\eta)$。代入 (3) 即证 (1)。

## 磁权平均

若[磁权概率](../light/magnet.md) $\pi$ 的支撑有未按 $d$ 伸缩的切线，则对每个 $L,U$ 仍有
$$
        \int m_X(L,U;\epsilon)\,d\pi(X)
                                      \ge c_{\pi,L,U}\epsilon^{4d-2}
                                     \qquad(\epsilon\downarrow0).    \tag{7}
$$
确实，对该权的平均线段密度有 $r^{-2d}[-P''(w)]$，在中点严格正，且在内段解析，故仍可固定 $f,\eta$ 使 $\int\mathcal I_X(f,\eta)d\pi\ne0$。于是有常数 $c_0>0$ 和正概率子集 $A$ 使其上 $|\mathcal I_X(f,\eta)|\ge c_0$。同一套截断适用，(2)–(6) 的常数对 $X$ 一致。谱读数的可测性可在共同带截断中把 $Z$ 换成 $-S/2$，用可数实光滑有界剖面以及长度谱恢复。故
$$
       \int_A m_X(L,U;\epsilon)\,d\pi
           \ \ge\ \frac{c}{\epsilon^2}
                       \int_A K_X(\epsilon)^{-2}\,d\pi
           \ \ge\ \frac{c\,\pi(A)^3}
                           {\epsilon^2(\int K_X(\epsilon)d\pi)^2}.
$$
由磁权条件最后一项给 (7)。上述结论容许真实谱对二点分布有正质量，也容许质量全在邻域内以小于一次的幂衰减。未从真实网排除这两种情形。
