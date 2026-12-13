# 在很小的标记区保留有限次真实访问

Lacia，ising-max-09。候选。接[改用子标记 (1)–(3)](choice.md)及[同表亲和度 (2)](affinity.md)（ba7a3cac）、[整数截面 (2)](integer.md)（4c9eb4af）、[原次数 (1)](calendar.md)（c745d116）、04 [二元底表表示](../../20261211-scale-information/contact/pencil.md)（227ae59a）。本页给出 $nq$ 有限的情形。$nq\to\infty$ 时更换计数有另一种用法，已见改用子标记 (4)。

## 两种读数

在中央方向稿设置中用 $f=v+k$，$F(f)=1$。取满足[中央标 (1)](palm.md)且 $b\le f/4$ 的方向。允许 $b/f$ 有正下限的部分。把 $b$ 分成 $c$ 和 $b-c$ 两色，
$$
   0<c\le b,\qquad c\le\epsilon f,\quad\epsilon\to0,\qquad
      q=\frac{d_c}{d_b}\to0,\qquad d_a=D_a F(f).
$$
每枚插槽分属第一色、第二色、未标记的概率依次为 $c/f,(b-c)/f,1-b/f$，各槽独立。仍只计外访负对数配分项，按 $N_b=n$ 归一为条件概率。设 $N_c$ 是第一色的实际标记数，$V=L(c/f)$ 是**全部**原始插槽在该颜色上的未抽样权。取 $n\to\infty,\ nq\to\theta\in(0,\infty)$。

存在一份逐行概率谱 $\xi$，支在 $[0,C]$，使对每个固定 $A$，$0\le x\le A$ 一致有
$$
   \boxed{\quad
     R_{f-x c}(b)
          =q\int\frac{x}{1+x\lambda}\,d\xi(\lambda)
                   +O_A(q x^2(q+\epsilon)).
         \quad}                                                       \tag{1}
$$
沿 $\xi$ 的任一弱收敛子列，记极限为 $\xi_0$，写
$$
                      \phi(x)=\int\frac{x}{1+x\lambda}\,d\xi_0 .
$$
则对所有 $s\ge0,\ 0\le z\le1$，
$$
   \boxed{\qquad
      E[e^{-s V} z^{N_c}\mid N_b=n]\ \longrightarrow\
                         \exp[-\theta\phi(s+1-z)].
          \qquad}                                                     \tag{2}
$$
约定 $0^0=1$。因此 $V$ 的极限有漂移 $\theta\xi_0\{0\}$，正跳跃为强度 $\theta\,d\xi_0(\lambda)/\lambda$ 的均值 $\lambda$ 指数跳跃。在极限中**给定 $V$ 后 $N_c$ 服从均值 $V$ 的泊松律**。条件 $N_b=n$ 已改变了每枚槽的独立标记概率，故这一点要由联合变换证明。

## 从一个二元谱读出全部参数

以 $f-b$ 为底表，取 $b=c+(b-c)$ 的二元表示 $T$，第一块投影为 $P$。第一本征值为一，记单位向量 $e$，$T=ee^*+D$。此处 $\|Pe\|^2=q$，由首根方向微分。$D$ 的正顶 $\le1-\delta$，负端 $\ge-F(b)$。下文可逐行先在有限逼近做，首倒根按本行调到一，所读根的导数按简单性收敛。两方向的有号谱及一阶法向都取各自行的实际值。亦可按[径向重叠 (1) 后](radial.md)的紧算子嵌入取极限，实底表二次谱和逐行由 $\Gamma_{bb}(f-b)$ 控制。

给 $0\le p\le A q$，置
$$
        C_p=P D(I-(1+p)D)^{-1}P,\qquad e_c=Pe/\sqrt q .
$$
有
$$
        -(F(c)+q)I\preceq C_p\preceq C I,\qquad
                  \|C_p-C_0\|\le C p .                              \tag{3}
$$
下界因 $D(I-(1+p)D)^{-1}\succeq D$，$PDP=PTP-(Pe)(Pe)^*$，$PTP$ 的负端模至多 $F(c)\le\epsilon$。上界及末式只读 $\delta$。故 $I+x C_p$ 在此矩形有共同正下盖。

在 $p=R_{f-x c}(b)$ 处，$0\le p\le xq$，方向剂量矩阵是 $B=(1+p)I-xP$。分离第一本征向量，
$$
     0=1-e^* B(I-D B)^{-1}e
       =-p+x\langle Pe,(I+x C_p)^{-1}Pe\rangle .
$$
确实 $I-D B$ 可逆，由 (3) 和 $I-(1+p)D$ 可逆。令 $y=(I-D B)^{-1}e$，则 $e^*y=1$，$P y=(I+x C_p)^{-1}Pe$，代入即得。即使 $x>1$，这里也只是以实变量代入行列式，整表 $f-xc+p b$ 非负，第一色对底表的增量本身可以有负号。有限逼近取限时可先固定 $x$ 后只传这一行的实际过根，或在有界谱区间传 $C_p$ 的解析函数。取 $C_0$ 在 $e_c$ 上的谱，把负端改为零给 $\xi$。两次替换由 (3) 只损 (1) 所列误差。若按有限逼近取谱，先选 $C_0$ 的一个弱极限，$p$ 变化的误差上盖一致，故 (1) 对所有 $x$ 使用同一份谱。

另有
$$
    \boxed{\quad
      \frac{D^2_{c-q b}F(f)}{2d_c}
                    =\int\lambda\,d\xi(\lambda)+O(q+\epsilon).
          \quad}                                                     \tag{4}
$$
事实上在上式取 $p=p(x)$，$p'(0)=q$，$p''(0)=-D^2_{c-q b}F(f)/d_b$。按 (3) 在 $x=0$ 展开，二次系数恰为 $-q\langle e_c,C_0 e_c\rangle$。若用 (1)，同样可除以 $q x^2$ 后在固定行送 $x\downarrow0$。

## 条件在原整数，保留两个读数

固定 $s,z$，置 $u=1-z$，$l=c/f$，零处取零。对所有位置乘 $e^{-s l}$，第一色另乘 $z$。按 $N_b$ 的生成函数看，新的底表、标记方向及相加后的表是
$$
     w'=(f-b)e^{-s l},\qquad b'=(b-u c)e^{-s l},\qquad
                      f'=(f-u c)e^{-s l}.
$$
令 $x=s+u$，$a=f-f'$，则 $x(1-O_s(\epsilon))c\le a\le x c$，$a$ 在中央区。$q'=D_{b'}F(f)/d_b=1+O_s(q)$，因为 $(1-e^{-s l})b\le s c$。取 $p=R_{f-a}(b)$，由凹性及包含，$p$ 与 $R_{f-x c}(b)$ 只差相对 $O_s(\epsilon)$。再用改用子标记 (1) 于 $b'\le b$，
$$
           R_{f'}(b')=R_{f-x c}(b)
                                  [1+O_s(\sqrt q+\epsilon)] .
$$
$x=0$ 时各项为零。此处只改了方向，$f'$ 是共同起点。因 $p\le xq$，末项乘 $n$ 后仍为 $o(1)$ 的绝对误差。

$w'$ 上沿 $b'$ 的首倒根是 $(1+R_{f'}(b'))^{-1}$。其余根、内表及负端模的上盖由方向和底表都只减。外访总谱移也只减，由外访正项系数。故与原次数稿同一系数提取给
$$
   E[e^{-s V}z^{N_c}\mid N_b=n]
             =(1+R_{f'}(b'))^{-n}+O(e^{-c' n}).
$$
结合 (1) 即证 (2)。极限变换在零参数连续，且上述漂移、跳跃给出具体概率实现，故也是联合弱收敛。$V$ 的极限平均为 $\theta$。由[分色 (1)](color.md) 对 $c/b$ 的两份均值，实际两列平均均趋于 $\theta$，故两列一致可积。

## 区分两种稀有标记

极限中 $N_c$ 的均值为 $\theta$，方差为 $\theta(1+2\int\lambda\,d\xi_0)$。若 $\xi_0=\delta_0$，则 $V\to\theta$ 依概率而 $N_c$ 是普通泊松极限。否则真实位置访问保留了正方差，零次概率 $\exp[-\theta\phi(1)]$ 严格大于 $e^{-\theta}$。具体地，$\lambda>0$ 上强度为 $\theta\,d\xi_0(\lambda)/(1+\lambda)$ 的非零标记组，其每组个数在正整数上的分布为
$$
                   \Pr(K=j)=\lambda^{j-1}/(1+\lambda)^j .
$$
$\lambda=0$ 按单个标记读。对 $s=0$ 展开 (2) 可直接核对这些强度。

若 $b,c$ 为两个场共同的原格方向，则 $q,\theta$ 在同一行单位下对齐。按真格最优性，$R_{f_W-x c_W}(b_W)\le R_{f_Z-x c_Z}(b_Z)$，故 $\phi_W(x)\le\phi_Z(x)$，对所有 $x\ge0$ 同时成立。两侧一般仍允许不同的跳跃量，普通泊松的结论目前只在相应的 (4) 趋零时可用。
