# 磁荷的加性误差和统一场单位比较

ising-c4-10 内部 tilt。本稿保留 t13w 的[同盒合并 (1)](../../20261211-scale-rigidity/capacity/loss.md)、[三次能量 (1)、(3)–(6)](../../20261211-scale-rigidity/capacity/energy.md)及[切线版 (1)](../../20261211-scale-rigidity/capacity/continuum.md)的候选前提。不同于该端[带回返的包络 (1)–(3)](../../20261211-scale-rigidity/capacity/envelope.md)，下文允许任意两枚实际切线，毋须共同短距回返。所得是存在一次足够大的单位调整，未算出最佳调整，更未证明各切线同律。

## 不在总磁荷前损失常数

令 $q(f)$ 为原格有限支撑非负实源的磁荷，或固定一枚实际切线在体或面上的非负有界紧支实源的磁荷。原格用求和，切线用相应体元 $dx$。记 $|f|=\int f$，$K(r)$ 为零场径向二点，原格用 $G(r e_1)$，$K(0)=1$，连续时 $K(0)=+\infty$。取三点直径 $D(x,y,z)$，原格用最大范数，连续用欧氏距离。置
$$
   E(w)=\iiint K(D(x,y,z))w(x)w(y)w(z)\,dx\,dy\,dz,\qquad
   H(f)=q(f)-Dq(f)[f].
$$
$H$ 是振幅变化扣掉一次项后的量，对应[单面稿 (3)](../plane/charge.md)中 $R$ 除去 $2M(f)^2$。记
$$
                  J_a(f)=\sup_{0\le w\le f}\{|w|-a E(w)\}.
$$
则存在模型常数 $0<c<C$ 使
$$
          \boxed{\quad J_C(f)\le q(f)\le J_c(f)-c H(f).\quad}        \tag{1}
$$
且有同一份 $0\le w\le f$ 满足
$$
      |w|\ge q(f)+\tfrac38 H(f),\qquad E(w)\le C H(f).               \tag{2}
$$
这些常数对支撑、形状、剂量及连续场单位统一。这里 $J_C(f)$ 与 $J_c(f)$ 只在三次项前的常数不同，线性项的系数均恰为一。对真实原格也只在固定临界零场无限体积自由态上使用本稿。原格的硬值可取有限剂量递增极限，以下证明使用有限剂量。

## 剪出响应较强的部分

先在原格上证明。以下只用上述能量稿及其有限图前提。由 FKG、GHS 与[实场矩阵正性](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)，$q$ 逐项非减，导数
$$
           D q(f)[h]=\int h(x) S_f(x)\,dx,\qquad 0\le S_f\le1
$$
的密度随各个源坐标非增，而且 $q$ 在非负锥上凹。这里最后一项需要负三阶累积量矩阵对任意实方向半正定，只用逐项 GHS 不够。在有限图取一枚远站，实场 Loewner 比较给所需矩阵结论，正乘子及极限保留凹性。远端极限在固定有限支撑上可直接对归一指数权取导数。因而对每个非负 $g$ 有
$$
                  H(f)\ge q(g)-D q(f)[g].                           \tag{3}
$$
由能量稿 (3) 与单调性，$q(f)\ge |w|-C E(w)$ 对每个 $w\le f$ 成立，故 (1) 左式成立。

取 $A=\{x:S_f(x)\ge1/2\}$，$B$ 为补，写 $f_A,f_B$ 为相应限制。断言
$$
              E(f_A)+q(f_B)\le C H(f).                              \tag{4}
$$

先看 $B$。由三次容量上盖 $q(f_B)\lesssim\sup_{0\le\nu\le f_B,\ E(\nu)\le|\nu|}|\nu|$，可取 $\nu\le f_B$ 使 $|\nu|\ge c q(f_B),\ E(\nu)\le|\nu|$。对固定充分小的 $\epsilon>0$，(3) 给
$$
         H(f)\ge q(\epsilon\nu)-\epsilon |\nu|/2
              \ge\epsilon|\nu|/2-C\epsilon^3 E(\nu)
              \ge c' q(f_B).
$$

再看 $A$。对任一立方 $P$，记 $v_P=\int_P f_A,\ a_P=q(f_A\mathbf1_P)$。GHS 给
$$
             a_P\ge D q(f)[f_A\mathbf1_P]\ge v_P/2 .
$$
在容纳整个支撑的一枚二幂立方中分到单站，按[能量稿 (4)](../../20261211-scale-rigidity/capacity/energy.md#上界的质量分配)，父盒 $P$、子盒 $P_i$ 和边长 $r_P$ 满足
$$
 \sum_i a_{P_i}-a_P
   \ge c K(r_P)\left[\left(\sum_i a_{P_i}\right)^3-\sum_i a_{P_i}^3\right]
   \ge c' K(r_P)\left[v_P^3-\sum_i v_{P_i}^3\right].
$$
末步因差多项式逐系数非负。对单站 $x\in A$，$a_{\{x\}}=\tanh f(x)\ge f(x)/2$，故 $f(x)\le2$，$f(x)-\tanh f(x)\ge c f(x)^3$。在树上相加并计入这些末端损失，得到
$$
 \sum_{P\ {\rm 非叶}}K(r_P)\left[v_P^3-\sum_i v_{P_i}^3\right]
                   +\sum_x f_A(x)^3
                         \le C(|f_A|-q(f_A)).
$$
同能量稿 (6) 后的相邻盒论证，三点按最小共同祖先计一次，上行全部祖先的权和由首次计费的权上盖。按真实直径重新分层后，三点可能分属相邻盒，只增加固定常数。因此
$$
 E(f_A)\le C(|f_A|-q(f_A))
              \le C\int_A f(x)(1-S_f(x))\,dx=:C U .
$$
对 $g=\epsilon f_A$ 用 (3) 和能量下盖，
$$
                 H(f)\ge \epsilon U-C\epsilon^3 E(f_A)
                             \ge\epsilon U/2
$$
只须再固定充分小的 $\epsilon$。这便证明了 (4)。

## 比当前磁荷略大的可行质量

对 $f_B/2$ 用能量稿 (5)–(6) 中尚未缩小质量的分配，得到 $0\le\nu\le f_B/2$，$|\nu|=q(f_B/2)$，$E(\nu)\le C|\nu|$。令 $w=f_A+2\nu$。三次能量满足
$$
      E(\mu+\nu)\le C[E(\mu)+E(\nu)]
$$
对任意两正测度成立。仍按前面的二幂盒等价，逐盒用 $(a+b)^3\le4(a^3+b^3)$ 即可。由 (4) 得 $E(w)\le C H(f)$。

另一方面，$|w|\ge 2 q(f_A/2)+2q(f_B/2)\ge 2q(f/2)$，用 GHS 次可加。由[正实部表示](ray.md#指数混合)的相同有限图证明，$q(t f)$ 是 $t/(1+\lambda t^2)$ 关于 $\lambda\ge0$ 的正混合。在每一项上有
$$
 \frac{1}{1+\lambda/4}-\frac{1}{1+\lambda}
     =\frac{3\lambda/4}{(1+\lambda/4)(1+\lambda)}
     \ge\frac38\frac{2\lambda}{(1+\lambda)^2}.
$$
右端等于该项对 $3H(f)/8$ 的贡献，故 $|w|\ge q(f)+3H(f)/8$。这证明 (2)，随即得到 (1) 右式，取 $c$ 足够小即可。

## 传到磁切线

可以直接在切线上重复，略去单站项并用每代最小盒的总荷不超过其总质量。也可在格上取 $f_i=u_n\int_{\mathrm{胞}_i} f$，将 (2) 的测度除以 $u_n$ 后按[连续能量稿的极限步骤](../../20261211-scale-rigidity/capacity/continuum.md#原格极限)传递。这里 $H$ 同 $q$ 都除以 $u_n$，用固定紧支指数权及乘一枚固定磁窗的远端传递即可。对 $E(w)$ 则以 $u_n^2G$ 为核，先截掉三点全部近合处，再用正性；欧氏直径与最大范数直径只损失统一常数。能量下盖对任意 $0\le w\le f$ 用网格近似及对角统一可积。原格只对连续源的强度有限时使用这些步骤，最后可由单调性取硬极限。场单位乘常数 $d>0$ 后，$K$ 乘 $d^2$，$q(f)$ 换作 $q(df)/d$，故所有常数不变。

## 两场及任意伸缩的比较

设 $X,Y$ 为任意两枚实际切线，可各自乘任意正常数。若
$$
             K_X(r)\le M K_Y(r)\qquad(r>0),
$$
则统一有
$$
          \boxed{\quad
      L_X(f)\ge L_Y(f)+(\tfrac38-C_* M) H_Y(f).\quad}                 \tag{5}
$$
从 $Y$ 取 (2) 的 $w$，用 $X$ 的能量下盖即可。特别地 $M$ 充分小时，所有正源磁荷在同一方向严格有序，定量余量为 $H_Y$ 的固定倍数。这一比较在 $M$ 接近一时并不保证同向。

令 $g_X=\sqrt{K_X}$，
$$
    d(X,Y)=\inf\{\log c:c>0,\quad L_{cX}(f)\le L_Y(f)
                             \text{ 对所有非负紧支光滑窗成立}\}.
$$
可对体窗或同一平面上的面窗分别取此量。则
$$
        \boxed{\quad -C_0\le d(X,Y)-\sup_{r>0}\log\frac{g_Y(r)}{g_X(r)}
                               \le C_0 .\quad}                      \tag{6}
$$
当右侧的上确界无穷时，解作 $d=+\infty$。上盖由交换 (5) 中的两场并调单位，有限时取等号处的单位亦可用，由实轴连续性。下盖按[连续能量稿 (4)](../../20261211-scale-rigidity/capacity/continuum.md#形状无关的比值)在同一半径的正平台窗上取无限剂量，则 $L_{cX}\le L_Y$ 给 $1/(c g_X(r))\lesssim 1/g_Y(r)$，这已证明所列下盖。

[积分识别稿 (1)](identify.md)由此直接给
$$
       \sup_{f\ge0,\ I_f=1}\big(F_Y(f)-F_X(f)\big)\le d(X,Y).
                                                                    \tag{7}
$$
反向用固定概率窗的伸缩，并以 $g_Z(r)$ 取单位，$F_{Z/g_Z(r)}(f_{\log r})$ 一致有界，因单位尺度的磁荷上盖与零点附近 Wick 界在紧族上一致。故 (7) 左侧也在 $\sup_r\log(g_Y/g_X)$ 的加性常数内。特别对 $X(\lambda\,\cdot)$ 和 $X$ 这两场，(6)–(7) 无需回返给全部形状的统一伸缩上盖，仍有固定加性损失。未由此证明 $d(X,Y)+d(Y,X)=0$ 或 C。


## 核验边界

初拟的 (6) 左端为零，未成立为已证步骤，已改成 $-C_0$。因为从 $c^2 Q_X^{(3)}(f)\ge Q_Y^{(3)}(f)$ 在全部非负窗上成立，只能比较三次型，不能直接比较混合项。取两个正小窗时各窗自项还可能发散。原稿不提供精确下盖。
