# 只读一枚远站的两种剂量

在题定无限格上令 $y_R=\lfloor R^2\rfloor e_1$，$M_R(f)=R^{-3}\sum_i f(i/R)\sigma_i$。这里下标表示半径。每次取一张非零、非负、光滑紧支窗 $f$。只读**同一枚远站**在正源下的平均自旋
$$
 m_{R,f}(t)=\frac{E[\sigma_{y_R}e^{t M_R(f)}]}{E e^{t M_R(f)}} .
$$
固定任意 $a>1$，例如取二，构造
$$
 \boxed{\quad
 B_R(f)=
 \frac{\displaystyle\int_0^\infty m_{R,f}(t)^2 m_{R,f}(at)\,dt/t^2}
      {\displaystyle\int_0^\infty m_{R,f}(t)^3\,dt/t^2}.
 \quad}                                                            \tag{1}
$$
读数用连续强度积分，每个积分位置只有两种相关剂量。既不测零场二点，也不比较两个不同窗的振幅。改变磁化单位、远站整体读数的倍数和源的公共单位都对 (1) 无影响。原格上 $1\le B_R(f)\le a^{1/3}$，由正场单调性与 Hölder 直接得到。分母正，零端用 $m=O(t)$，无穷端用 $m\le1$。

## 结论与输入

采用同题[远端响应与场律恢复 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[单窗传递 (1)–(2)](../../20261211-conformal-locality/choice/magnetic/window.md)及[两团合并 (2)](../../20261211-tangent-uniqueness/defect/merge.md)的候选输入。本证明只用合并时的**零阶可加极限**。保留上游的纸面状态，不要求预先存在尺度律或共形协变。则
$$
     \boxed{\qquad
       \mathrm C\quad\Longleftrightarrow\quad
       \text{对每一张 } f,\quad B_R(f)\text{ 在实 }R\to\infty
                                \text{ 时收敛}.
     \qquad}                                                      \tag{2}
$$
本稿给出逐对结论。两枚正倍数不同类的切线，在某张 $f$ 上有严格不同的读数。尚未证明 (1) 的全格距收敛。

## 切线读数

为证明取一个通常的单位 $X_R(f)=u_R M_R(f)$，$u_R$ 例如选使高斯参考窗方差一。沿 $X_R\Rightarrow X$ 的列，上述输入给
$$
    \frac{m_{R,f}(u_R t)}{u_R G(0,y_R)}
          \longrightarrow q_{X,f}(t)=L_X(tf),\qquad
      0\le \frac{m_{R,f}(u_R t)}{u_R G(0,y_R)}
                              \le C_f\min(t,1).                    \tag{3}
$$
小强度用 GHS 和 $G(i,y_R)/G(0,y_R)\lesssim1$。大强度对 $e^{tX_R(f)}/E e^{tX_R(f)}$ 用远端响应稿 (2) 及局部首项的一阶范数上盖，该非负变量均值为一。极限 $q$ 连续、有界、非减，$q_{X,f}(t)/t\to\int f$ 于零端，$q_{cX,f}(t)=q_{X,f}(ct)/c$。在 (1) 换元后，(3) 允许两边积分分别传递，得到只需把 $m$ 换成 $q$ 的 $B_X(f)$。

固定有限组窗 $f_1,\ldots,f_k$。任取正整数 $n_i$，将每一类平移出 $n_i$ 份，使所有副本相距趋于无穷。可每次将新窗从已有的有限组送远，作逐次极限。响应合并极限和 GHS 给
$$
        q_{X,\mathrm{sum}}(t)\longrightarrow \sum_i n_i q_{X,f_i}(t),
            \qquad q_{X,\mathrm{sum}}(t)\le\sum_i n_i q_{X,f_i}(t).
$$
因此若 $B_X=B_Y$ 于所有正窗，记 $q_i=q_{X,f_i}$，$v(t)=\sum_i z_i q_i(t)$，有多项式恒等式
$$
 \begin{aligned}
     P_X(z)&=\int_0^\infty v(t)^3\,\frac{dt}{t^2},&
     A_X(z)&=\int_0^\infty v(t)^2 v(at)\,\frac{dt}{t^2},\\
                     A_X P_Y&= A_Y P_X .                            \tag{4}
 \end{aligned}
$$
只需正整数格点上的恒等式就够，逐变量延拓。$z_i$ 是**副本数**的代数延拓，和给窗乘强度不同。

## 分母三次型不可约

在参与 (4) 的窗表中可以预置有限张窗，使 $P_X$ 在复数域不可约，且 $A_X$ 不与 $P_X$ 成比例。后面随意加入新窗，这两个性质都保留，因任何非常数齐次因子在新变量取零后的限制若非零仍有原次数。

先固定某个窗 $f$，写 $q=q_{X,f}$，取 $f,b f,b^2 f$，$b>1$。分别把对应的多项式变量乘 $1,b^{-1/3},b^{-2/3}$。令 $r(x)=e^{-x/3}q(e^x)$，则 $r\in L^3(\mathbb R)$，且 $P_X$ 变成
$$
           \int_\mathbb R
                  \left(\sum_{j=0}^2 z_j r(x+j\log b)\right)^3 dx .
$$
当 $b\to\infty$，逐系数趋于 $(\int r^3)(z_0^3+z_1^3+z_2^3)$，先截断再用 Hölder 即可。后三元三次式的射影曲线光滑，故不可约。直接看，若含一次因子，相应直线必与剩余二次式在复射影平面相交，交点使三项偏导数同时为零，矛盾。可约齐次三次式在系数射影空间内闭，因它是一次式与二次式的射影空间乘积在乘法下的紧像。固定一个充分大的有限 $b$ 即得所需的不可约性。

## 用三重乘积消掉强度相位

对 $0<s<1$ 写
$$
       M_{X,f}(s)=\int_0^\infty q_{X,f}(t)t^{-s}\,\frac{dt}t .
$$
有限严格正，且在开带内全纯。对三个任意窗 $f_1,f_2,f_3$，取 $s_i>0$、$s_1+s_2+s_3=1$。在 $P_X$ 的三线性极化中，让第二、三窗分别乘 $b,c>0$，再按 $b^{-s_2}c^{-s_3}\,db\,dc/(bc)$ 积分。Tonelli 和换元给
$$
 \iint\int
      q_{X,f_1}(t)q_{X,f_2}(bt)q_{X,f_3}(ct)
          \frac{dt}{t^2}\frac{db}{b^{1+s_2}}\frac{dc}{c^{1+s_3}}
       =\prod_{i=1}^3 M_{X,f_i}(s_i).                              \tag{5}
$$
对 $A_X$ 的极化则将任意一腿加速 $a$ 倍再平均，右端多乘
$$
                   \frac{a^{s_1}+a^{s_2}+a^{s_3}}3 .
$$
这在开单纯形上非常值。即使只用同一 $f$ 的强度倍数，若所有有限延长表中 $A_X$ 都与 $P_X$ 成比例，该比例由首窗固定，与 (5) 矛盾。故能固定有限延长表排除比例。

由 (4) 及多项式唯一分解，$P_X$ 整除 $P_Y$，相同次数给出
$$
                        P_Y=d P_X,\qquad d>0.                     \tag{6}
$$
比例 $d$ 由首窗固定，对任意新窗都相同。再用 (5) 得
$$
  \prod_{i=1}^3\frac{M_{Y,f_i}(s_i)}{M_{X,f_i}(s_i)}=d .
$$
固定另两项，单项比值只依赖 $s$，记为 $r(s)$。沿单纯形对 $\sum_i\log r(s_i)=\log d$ 求导，任意两个和小于一的正参数处导数相同，借更小第三点连通其余，故 $r(s)=e^{\alpha+\beta s}$。又 $(1-s)M_{X,f}(s)\to\int f$ 于 $s\uparrow1$，对 $Y$ 同样，故 $\alpha+\beta=0$。在开带内解析延拓，取任意一条竖线用通常的 Fourier 唯一性，得
$$
            q_{Y,f}(t)=\lambda^{-1}q_{X,f}(\lambda t),
                 \qquad \lambda=e^\beta,\qquad d=\lambda^{-2}.     \tag{7}
$$
这恰好是 $\lambda X$ 的磁荷。由[远端磁响应恢复](../../20261211-tangent-uniqueness/transport/charge.md)得 $Y$ 和 $\lambda X$ 同律。这就证明 (2) 的反向，正向由 (3) 和单位不变性成立。

## 纯幂还需的一个读数

还可以从同一枚自旋同一窗中单独取回有量纲的单位。令
$$
   I_{k,R}(f)=\int_0^\infty m_{R,f}(t)^k\frac{dt}{t^2},\qquad
   J_R(f)=\frac{I_{2,R}(f)^3}{I_{3,R}(f)^2}.
$$
它随窗权正齐次，改变远站读数的公共倍数无影响。沿 (3) 所在列，
$$
               u_R J_R(f)\longrightarrow
        \frac{(\int q_{X,f}^2\,dt/t^2)^3}
             {(\int q_{X,f}^3\,dt/t^2)^2}\in(0,\infty).           \tag{8}
$$
因此在 (2) 右侧成立时，任选一枚固定正窗即可用 $J_R(f)$ 定标得到非零全极限。若还要求纯幂，则额外只需这一窗的 $R^\Delta J_R(f)$ 有有限正极限，且此条件必要。所有结论都保留 (3) 与磁荷恢复的前提。

上面的证明还给出更简短的另一选择。若仅比较各窗的 $I_{3,R}(f)/I_{3,R}(g)$，其全族收敛等价于 C。直接从 (6) 及其证明后半段接入即可，免去不可约性。
