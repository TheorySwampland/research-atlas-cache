# 两枚消矩窗检出任意阶三次外响应

沿用[跳核稿](jump.md)的对象和条件输入。特别采用 ising-c4-06 [局部报告][input]及[单腿正则性 (1)][residual]，真实切线的 Wick 矩上盖和外壳相容性。以下是候选推导。这里不假设任何伸缩律，也不要求非零外响应先由二点检出。

## 局部读数

取 $n\ge2$ 为偶数，$f_i\in C_c^\infty(\mathbb R^3)$ 为固定实窗。只要求头两个窗满足
$$
       \int z^\alpha f_i(z)\,dz=0
          \quad (|\alpha|<6,\ i=1,2).                              \tag{1}
$$
记 $f_{i,x,r}(z)=r^{-3} f_i((z-x)/r)$，$g(r)=\sqrt{K(r)}$。在 $Q$ 内的 $x$ 读
$$
 U_i=X(f_{i,x,r})/g(r),\qquad B=\prod_{i=3}^n U_i,\qquad
 L_i=\frac{\sqrt t}{g(r)}Y(J_0*f_{i,x,r}),\qquad Z_i=U_i-L_i .
$$
空积取一。$J_0=\chi K$ 是[跳核稿](jump.md)中截断在单位球的裸协方差，和精度跳核不同。$Q$ 是体积一的立方，$Y=W+\sqrt t X$ 是真报告，$t$ 在固定紧正区间。记 $P_L$ 为给定 $D_L=(-L,L)^3$ 内报告的条件期望。取如下报告读数，$\operatorname{Cov}_L$ 也是给定这些报告，
$$
 \begin{split}
 W_L(x,r)&=\operatorname{Cov}_L(U_1,U_2)\,P_L B
                        +\operatorname{Cov}_L(Z_1 Z_2,B)\\
          &=P_L(Z_1 Z_2 B)-(P_L Z_1)(P_L Z_2)P_L B,\\
 \mathcal W_{X,H,t}(r;\mathbf f)&=
                   \lim_{L\to\infty}H\int_Q W_L(x,r)\,dx .
 \end{split}                                                       \tag{2}
$$
第二行在覆盖两枚 $L_i$ 支撑的大盒上成立。$n=2$ 时这正是普通后验协方差的双窗读数。一般 $n$ 还要加一项条件协方差，不可以只用第一项。

## 有统一正幂的比较

记 $X_{[r]}=X(r\,\cdot)/g(r)$，$H_{[r]}(F)=r^{-3}H(F(X_{[r]}))$。$A$ 为 $H$ 的三次上盖常数。有只依赖磁滑动幂的一枚 $\delta>0$，满足
$$
 \boxed{\quad
 \left|r^{-3}\mathcal W_{X,H,t}(r;\mathbf f)
      -H_{[r]}\left(\prod_{i=1}^n X_{[r]}(f_i)\right)\right|
                   \le C_{\mathbf f,t} A r^\delta
                        \qquad(0<r\ll_{\mathbf f}1).
 \quad}                                                            \tag{3}
$$
右边 $H_{[r]}$ 的自变量指在新单位下的磁读数。这里可取任意 $0<\delta<2-p_+$。常数对全部实际切线及该紧强度区间一致。

令 $\mathcal S$ 为实际切线和三次常数至多一的相容响应构成的全体对，响应按[周期逼近 (1)][cycle]取中心化、平移正交和翻号不变。则
$$
 \boxed{\quad
 \lim_{r\downarrow0}\sup_{(X,H)\in\mathcal S}
       r^{-3}|\mathcal W_{X,H,1}(r;\mathbf f)|
   =\sup_{(X,H)\in\mathcal S}
                 \left|H\left(\prod_{i=1}^n X(f_i)\right)\right| .
 \quad}                                                            \tag{4}
$$
对满足 (1) 的所有这些测试，(4) 的左边都为零，等价于所有实际切线都没有非零三次相容外响应。这是 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 的一个充分条件，调用[周期逼近][cycle]时保留其全部上游前提。**左侧的消失仍待证明。**

## 第一项的展开

在固定 $r$ 下，$U_i,B,L_i$ 各有所有固定阶矩，实际上对小 $r$ 一致。$U_i,B$ 用 Wick 上盖和换单位，$L_i$ 用局部平方可积的 $J_0$ 及报告的二次型，再用高阶矩上盖即可。用完整观测壳，在固定中心区域的信号上，给定 $D_L$ 内报告后再给远方记录，条件边际密度比与一的差有任意负幂的各阶矩上盖，见[报告输入][input]所引的[错配屏蔽 (3)][shield]。因而对固定阶乘积 $F$，
$$
        \|P_{L'} F-P_L F\|_b\le C_{b,N}L^{-N}
                \qquad(L\le L'\le 2L,\ 1\le b<\infty).
$$
这里只用 $F$ 为上面的局部信号乘积或再乘有界范围内的 $L_i$。确实先给定外资料，用相对密度误差乘 $P_L |F|$，再用 Hölder 和 Jensen。报告中的 $L_i$ 可直接提出。同一论证把 $H$ 换成距中心 $\asymp L$ 的外壳代表时，给出 $H(P_L F)-H(F)=O_N(A L^{3-N})$。这些不等式可先在格上证明，对有界柱先取极限再用共同矩界截断，或直接用有界区报告密度传递。

由相邻大盒比较，(2) 极限存在，各项在半宽 $L$ 截断的误差均为 $O_N(A L^{-N})$。第一项极限等于 $H(Z_1 Z_2 B)$ 的单位体积配对。令 $\psi_i=J_0*f_{i,x,r}$。平均噪声，得
$$
 H(Z_1 Z_2 B)
   = H\left[\left(U_1-\frac{t X(\psi_1)}{g(r)}\right)
           \left(U_2-\frac{t X(\psi_2)}{g(r)}\right) B\right]
          +\frac{t\langle\psi_1,\psi_2\rangle}{K(r)}H(B).         \tag{5}
$$
按以 $x$ 为心的半径 $d=2^j r$ 分壳，前固定若干壳合并到中心球。写 $\psi_{i,d}$ 为对应限制。由 (1) 及[逆谱稿][inverse]的 Laplace 表示求到六阶导数，
$$
 |\psi_{i,d}|\le C (r/d)^6 K(d),\qquad
 \left\|\frac{X(\psi_{i,d})}{g(r)}\right\|_b
   \le C_b (r/d)^6 T(d)\frac{g(d)}{g(r)}
   \le C_b T(r)(r/d)^{6-p_+} .                                   \tag{6}
$$
前式在 $d\asymp r$ 时直接积分 $K$，其它壳在 $J_0$ 上用 Taylor 余项。中间式用半径 $O(d)$ 球上的磁矩上盖，固定阶非整数指数用更高偶矩。所有窗在一固定球内，壳上的指示函数可作有界近似。

带一份 $\psi_{i,d}$ 的项，作用 $H$ 只付 $CA d^3$。两份分别在 $d,d'$ 的项，付 $CA\max(d,d')^3$。因 $6-p_+>3$，连同 (6) 求和，所有这些项合计 $O(A r^3 T(r))$。又
$$
    \|\psi_i\|_2^2\le C\sum_{d\ge r} d^3 (r/d)^{12}K(d)^2
                           \le C r^3 K(r)^2 ,
$$
其中和为二幂和，故 (5) 最后一项也至多 $CA r^3 T(r)$。因此第一项只余 $H(\prod U_i)$，误差有上述上盖。

## 两个条件均值

取 $R_{D_L}(z)=M_{D_L}(z)-\sqrt t\,Y(J_0(z-\cdot))$。由 Fubini，
$$
        P_L Z_i=g(r)^{-1}\int f_i(u)R_{D_L}(x+ru)\,du .
$$
本段只须两窗均值为零。用[单腿正则性][residual]在 $Q$ 的固定加大盒内作空间差分，得到
$$
 \|g(r)P_L Z_i\|_{L^2(dx|_Q\otimes\Pr)}\le C r .
$$
另一方面，任一固定有限阶的同类范数有共同常数上盖，因为[报告输入 (3)][input]给 $M$ 的局部各阶界，卷积项也有各阶界。插值得对任一 $\epsilon>0$，存在 $b>2$ 使 $\|P_L Z_i\|_{L^b}\le C_\epsilon r^{1-\epsilon}/g(r)$。对 $P_L B$ 用 Jensen 给共轭的 $b/(b-2)$ 阶上盖。因此
$$
 \left| H\int_Q(P_L Z_1)(P_L Z_2)P_L B\,dx\right|
       \le C_\epsilon A L^3 r^{2-2\epsilon}/K(r)
       \le C_\epsilon A L^3 r^{3+(2-p_+)-2\epsilon}.
$$
取 $L=r^{-\epsilon}$，使 $5\epsilon<2-p_+-\delta$，再在上段大盒尾界取 $N$ 足够大，得到 (3)。这是必须同时处理两条腿的位置。一条腿的空间一阶差分不足以支付三次费用。

## 测试的完备性

实际切线集合在每个固定换单位下双向封闭，$H\mapsto H_{[r]}$ 同样保留全部条件和常数界，逆换元取 $1/r$。所以 (3) 给 (4)，不存在先固定一条轨道、却在取极限时把它当作全部轨道的步骤。

设某个 $(X,H)$ 对全部满足 (1) 的测试有 $H(\prod_i X(f_i))=0$。对每个偶阶 $n$，其矩泛函 $T_n$ 是温和分布。具体地，将 $\mathbb R^3$ 按单位立方作光滑局部分割，每个变量固定支在一个立方时，乘积配对由三次密度界和 Wick 上盖控制在 $C_n(1+\max_i |x_i|)^3\prod_i\|f_i\|_\infty$，$x_i$ 为相应立方中心。按立方求和给 Schwartz 连续性，再用核定理。平移不变性使 $\widehat T_n$ 支在 $\sum_i k_i=0$。

在任意两个不同槽中各选六阶偏导作为窗，其余槽任意。导数窗满足 (1)，由对称性和测试张量积稠密性，对所有 $i\ne j$ 及所有坐标 $a,b$，
$$
                   k_{i,a}^6 k_{j,b}^6\,\widehat T_n=0 .
$$
故支撑上至多有一个非零动量，再由动量和为零，支撑只能是原点。于是 $T_n$ 是多项式。

若该多项式非零，设最高总次数为 $m$。用某一组固定测试窗检出最高次项，再把各窗作保持质量的统一伸缩 $R$。所得配对增长如常数乘 $R^m$，而三次界与换单位给 $C R^3 g(R)^n$ 的上盖。因 $g(R)\le C R^{(p_+-3)/2}$ 于 $R\ge1$，$n\ge6$ 时上盖趋零，$n=4$ 时为严格次线性，$n=2$ 时为严格次二次。因此四点只可能常数，二点至多一次，后者因整体反演不变亦只能是常数。两种常数都为零，因为 $R\downarrow0$ 时 $R^3 g(R)^n\le C R^{3+n(p_--3)/2}\to0$ 对 $n=2,4$ 均成立。所有偶矩消失，奇矩和常数本就消失，局部磁多项式由次高斯矩和柱函数逼近在二次空间稠密，得 $H=0$。

作为结果，若 C 失败且上述候选输入成立，某一固定偶阶、固定窗表就会在**每一充分小半径**使 (4) 左侧取上确界前的绝对值对某一对 $(X,H)$ 至少为 $c r^3$。该对允许随半径变动。无需假定某枚切线或某份响应自身有齐次性。

[cycle]: ../../20261211-scale-rigidity/mirror/cycle.md
[input]: ../../20261211-c4-06-exterior-response/information/input.md
[residual]: ../../20261211-c4-06-exterior-response/information/residual.md
[shield]: ../../20261211-tangent-uniqueness/box/mismatch.md
[inverse]: ../../20261211-tangent-uniqueness/rigidity/inverse.md
