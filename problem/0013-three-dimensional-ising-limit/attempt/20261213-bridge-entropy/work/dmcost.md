# 中心附近必须有两枚读数，还要有一枚分开的读数

本页接[有限自旋发散](dmspin.md)、[类空通量叠加](dmnull.md)与 02 [内部质量型 (1)][mass]，条件为同一条 (Z+) 轨道。使用[质心发散][cen]的共同谱、单位换算和纯迹有理波。全部为纸面候选。

## 1　固定自旋、固定质量倍率与固定横向频带

在原物理单位下记
$$
       \Pi=\mathbf1_{\{M\in I,\ S=s\}},\qquad s\in\{2,-2\},
       \quad I\Subset(0,\infty).
$$
可取 $I,s$ 和一个横向频率紧环 $K=\{\alpha\le |k|\le\beta\}$，使每个固定正整数 $N$ 都有
$$
 \boxed{\qquad
       \sup_g\|\Pi G_g v_R\|\longrightarrow\infty,\qquad
     \operatorname{supp}\widehat g\subset K,\quad
     \max_{0\le j\le 2}\sup_x\langle x\rangle^N |g^{(j)}(x)|\le1 .
       \qquad}                                                     \tag{1}
$$
这里 $g$ 取实 Schwartz 窗，$\langle x\rangle=(1+x^2)^{1/2}$，$v_R$ 为[有限自旋稿](dmspin.md)的归一迹波。对 $v_R$ 先作任意有限凸平均也成立，只要求最小 $R$ 趋无穷。此处上确界允许随 $R$ 变化。用 $X[R]$ 的单位看，输入固定为 $v(X[R])$，输出质量和横向频率都在 $R$ 的固定倍率带，$S$ 仍精确等于 $s$，所需范数的比较量为 $R^{-1/2}$。

证明。对前两稿的 $A^*$ 用通量叠加。先把 $\Psi_R$ 的 $M$ 限在一小固定区间 $[0,c_0]$，误差在物理一次能量图中趋零。记 $q$ 为输入光壳片、$p$ 为 $A$ 的转移片，片心满足 $q-p$ 为严格正类时，故在 $p\cdot\ell=0$ 两根上 $q\cdot\ell=(q-p)\cdot\ell$ 有共同正下界。缩小片后，所有所用方向上输入 $b$ 留在正紧带。$k$ 亦留在一共同紧段。

进入每个方向的 $db\,dk/b$ 表示后，可把入波换成
$$
                 h_\theta(b,k)\otimes v_R ,
$$
其中 $h_\theta$ 就是 $h$ 在零质量处的换元。特别 $h_\theta$ 是一致光滑的紧支族。此处保留上述质量截断。标量无相位，$a=(k^2+M^2)/(2b)$ 的改变量为 $O(M^2)$，故误差范数为 $O(\|M^2v_R\|)=O(R^{-3/2})$，通量只多花有界的 $b$。同理在入侧平移 $-t\bar\ell$ 后可将 $a$ 换成 $k^2/(2b)$，误差为 $O(|t| R^{-3/2})$。再撤去张量积中 $v_R$ 的质量截断，仍只用通量的 $b$ 界。所有误差可对 $\theta,t$ 积分。

出侧平移同 $\Pi$ 对易。静止自旋投影在适配标架仍是同一内部投影，因为变换同一质量上的静止标架只差平面转动。取 $k$ 的 Fourier 对偶 $Y$，至多需估
$$
  \left(\int b\,db\,dY\, |H_{\theta,t}(b,Y)|^2
             \big\|\Pi G_{g_\theta(t,Y+\cdot)}v_R\big\|^2\right)^{1/2},
$$
$H_{\theta,t}$ 是平移后外波的横向 Fourier 变换，$Y$ 迅降而每个固定半范数对 $t$ 至多多项式增长。剖面窗 $g_\theta$ 见[通量叠加 (1)](dmnull.md)，对 $t$ 迅降。平移 $Y$ 只多付 $\langle Y\rangle^N$，实虚部分开可共用一个对称频环。因此积分给出的上盖为 (1) 的上确界乘固定常数，另加 $o(1)$。由[有限自旋发散 (1)](dmspin.md)得证。所有误差在凸平均下仍可用。

## 2　质量型同普通范数交替使用

取光滑实窗 $g$，支在区间 $B$ 内，$\|g\|_{C^2}\le1$。取同中心区间 $B'$，两头各扩大二，记
$$
    c=P(B'),\qquad
    D=\int_{x\in B'}\int \min(1,|x-y|^2)\,P(dx)P(dy).
$$
有与 $R,B$ 无关的上盖
$$
            \boxed{\quad
               \|\Pi G_g v_R\|^2
                     \le C_I(\mathbb E_{v_R} c D+ R^{-1}) .
             \quad}                                               \tag{2}
$$
$\mathbb E$ 对内部向量的平方谱积分，不除范数。取 $0\le h\le1$，在 $B$ 的一邻域为一、支在 $B'$，有共同二阶界，记 $U=G_g$，$V=G_h$。先对 $U(1-V)$ 用普通范数。若 $x\in B$ 且 $1-h(y)>0$，则 $|x-y|\ge1$，故 $|U(1-V)|\le D$，又 $D\le c$。

余下对 $UV$ 用硬质量
$$
 \begin{split}
   (\inf I)^2\|\Pi UVv_R\|^2
      &\le\|M UVv_R\|^2\\
      &=\Re\langle M^2v_R,U^2V^2v_R\rangle
          +\mathbb E_{v_R}\operatorname{Var}_{P}(Vg'+Uh').
 \end{split}                                                       \tag{3}
$$
此为[内部质量型][mass]的乘积式，亦可对双交换子两次使用 Leibniz 法则，单窗双交换子极化后与所有乘子交换。第一项为 $O(R^{-1})$。对第二项，$|U|,|V|\le c$，导数差的平方至多 $C\min(1,|x-y|^2)$，且两点在 $B'$ 外时为零。写方差为独立两抽样平方差的一半即得 $\le C c^2D$。两部分合并即 (2)。若只对整个 $G_g$ 用质量型，所得是 $\mathbb E D$，会漏掉同一点谱上**再命中一次**的因子。

## 3　一个三抽样的必要发散

令 $d=1/R$，$Y=X[R]$，$v=v(Y)$。给定位置谱点后 $x,y,z$ 独立按同一 $P$ 抽样。对任意固定 $n>0$ 有
$$
 \boxed{\quad
     \frac1d\,\mathbb E_v
     \iiint
       \frac{\min(1,|x-y|^2/d^2)}
          {\langle x/d\rangle^n \langle z/d\rangle^n}
                       \,P(dx)P(dy)P(dz)
              \longrightarrow+\infty .
     \quad}                                                        \tag{4}
$$
为证明，先在原单位下取同一三抽样函数，式中 $d$ 换成一，记作 $L(P)$。将 (1) 的窗在 $|x|\lesssim1$ 及 $|x|\asymp2^j$ 分片，每片按 $C2^{-jN}$ 归一后用 (2)，相应 $B'$ 含于 $|x|\lesssim2^j$，故 $cD\le C_n2^{2jn}L(P)$。取 $N>n+1$ 按范数求和，得
$$
      \sup_g\|\Pi G_g v_R\|^2
                   \le C_{I,n,N}(\mathbb E_{v_R} L(P)+R^{-1}).
$$
由 (1) 左侧发散，换单位 $R$ 后用 $v_R$ 含 $\sqrt R$ 因子，得到 (4)。若有 (Z+) 不变概率，同一式在固定单位切线上依概率趋无穷，因为沿每列 $R\to\infty$，旋转到 $X[R]$ 的异常量逐轨道趋无穷，再用不变性。

还可以在 (4) 仅保留几乎全部概率集中于任何固定小邻域的谱点。具体固定 $0<\epsilon<1$，只留
$P([-\epsilon,\epsilon])>1-\epsilon$，结论不变。由[一次抽样密度 (1)][density]，对 $F=P(1-e^{-x^2})$，在原点邻域 $\mathbb E_v F^2 P(dx)$ 有一致有界密度。被去掉的谱点上 $F\ge \epsilon(1-e^{-\epsilon^2})$，因而它们给 (4) 的贡献在 $n>1$ 时为 $O_\epsilon(1)$，对任意 $n>0$ 可先在保留部分用更大指数。类似地可要求真长度 $\Lambda\ge C_0 d$，因为[质心发散 (3)][cen]给 $\|\mathbf1_{\Lambda\le C_0 d}v\|^2=O_{C_0}(d)$。

(4) 同时惩罚两种情形。若近中心只有少量样本，两个邻近读数要付两次概率。若几乎全体样本集中在比 $d$ 更细的一小团，则分离因子会变小。已有的[两次抽样 (1)][narrow]控制一枚样本在 $d$ 内、另一枚在较宽的 $l$ 外。取 $l$ 同 $d$ 可比时该上盖还未到 $O(d)$。本页也未排除典型小团的宽度恰与观测尺度相合，同时极小远尾承载真长度的情形，故没有消去 (Z+)。

[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[cen]: ../../20261213-single-source-dynamics/work/centroid.md
[density]: ../../20261213-single-source-dynamics/work/position.md
[narrow]: ../../20261213-single-source-dynamics/work/narrow.md

## 4　按构型交替时保留符号

还有一个能看见局部平坦性的必要条件。仍用 (1) 的固定横频环，记 $\mathscr G_N$ 为该式的窗族。同 (4) 的 $Y,d,v$，写
$$
    U=P(g(x/d)),\qquad V=\operatorname{Var}_P(g'(x/d)).
$$
$g'$ 是对原窗的导数，不含 $1/d$。对任意固定 $\lambda>0$ 有
$$
 \boxed{\qquad
    \frac1d\,\sup_{g\in\mathscr G_N}
       \mathbb E_v\left[
           U^2\mathbf1_{|U|\le 2\lambda V}
                  + V\mathbf1_{|U|\ge\lambda V}\right]
                         \longrightarrow\infty .
      \qquad}                                                      \tag{5}
$$
也可把方括号换成 $\min\{V,U^2/V\}$，在 $V=0$ 取零。这里 $g$ 的全部普通矩为零，第一项先**带号抽样**再平方。第二项同时要求导数能分开样本且带号均值与方差的比不太小。该项没有 (4) 中额外的 $z$ 权，(4)、(5) 分别成立。

证明在原物理单位下写 $U=P(g), V=\operatorname{Var}_P(g')$。乘子梯度平方满足
$$
       \Gamma(U)=V,\qquad
       \Gamma(V)=\operatorname{Var}_P(2(g'-P(g'))g'')
                   \le 4V .
$$
取光滑 $0\le\chi\le1$，在 $|s|\le1$ 上为零，在 $|s|\ge2$ 上为一，令
$$
       W_\epsilon=U\chi\!\left(\frac{U}{\lambda(V+\epsilon)}\right).
$$
用普通范数估计 $(U-W_\epsilon)v_R$。对 $W_\epsilon v_R$ 用 (3) 的质量型。对 $U,V$ 求偏导分别有 $O(1),O(\lambda)$ 上盖，且两者只在 $|U|\ge\lambda(V+\epsilon)$ 时可能非零。故梯度平方至多
$C(1+\lambda^2)V\mathbf1_{|U|\ge\lambda(V+\epsilon)}$。
光滑函数的质量型按[位置密度 (2)–(4)][density]在乘子紧值域的多项式逼近，先固定 $\epsilon>0$。在最终数值上盖送 $\epsilon\downarrow0$，得到 (5) 方括号的上盖乘固定常数，另加 $O(R^{-1})$。由于 $V\le1$，该括号逐点至多 $C_\lambda\min\{V,U^2/V\}$。再用 (1) 换单位即得。这里没有将第二个量误作 $U^2$，直接在 $|U|\asymp\sqrt V$ 处切换会付出 $\Gamma(V)$ 的代价。

另有对水平阈值 $t>0$ **一致**的式子
$$
  \frac1d \sup_{g\in\mathscr G_N}\ \inf_{t>0}
        \mathbb E_v\left[
            U^2\mathbf1_{|U|\le 2t}
                 +V\mathbf1_{|U|\ge t}\right]\longrightarrow\infty .
$$
证明用 $W=U\chi(U/t)$，对 $U$ 的导数绝对值与 $t$ 无关地有界，故可对每一个 $g$ 在最后取下确界。此处阈值可以依赖切线和窗，不能依赖共同谱点。
