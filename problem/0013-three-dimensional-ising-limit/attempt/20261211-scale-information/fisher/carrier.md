# 三枚避开零频的磁窗可以合成一枚任意磁窗

## 命题

$X$ 是三维最近邻临界零场无限体积自由态的任一真实磁切线，允许固定正常数倍。记
$$
       \mathcal P_n(f_1,\dots,f_n)=E\prod_{i=1}^n X(f_i),\qquad
       D f(x)=-3f(x)-x\cdot\nabla f(x).
$$
$\mathcal V$ 表示实 Schwartz 窗中 Fourier 变换光滑且紧支在 $\mathbb R^3\setminus\{0\}$ 的部分。令 $T$ 是局部读数上相容的线性泛函，假设每个半径 $R\ge1$ 的中心球内有
$$
                   |T(F)|\le C(1+R)^\lambda E|F|
                       \quad(\lambda<\infty).                       \tag{1}
$$
对 Schwartz 窗的乘积先在中心球以二幂截断，按 (1) 和 Wick 延拓。外相容、平移不变、翻号偶的三次以下响应只是其特例。

取实常数 $c$ 和实偶 Fourier 乘子 $B$，其符号 $b$ 在零以外光滑，并满足
$$
  \sup_{|p|\ge1}|p|^{|\gamma|}
                     |\partial^\gamma b(p)|<\infty
                     \quad\text{对每个多重指标 }\gamma .            \tag{2}
$$
允许 $b$ 在原点任意增长。若对每阶 $n$ 和全部 $f_i\in\mathcal V$ 有
$$
  T\left(\prod_i X(f_i)\right)
      =\sum_i \mathcal P_n(f_1,\ldots,(cD-B) f_i,\ldots,f_n),
                                                                    \tag{3}
$$
则 $b$ 在整个非零频率区为同一个常数 $b_0$，且 (3) 以 $B=b_0 I$ 对一切实 Schwartz 窗成立。尤其此式对紧支光滑实窗成立。这里各槽分别避开零频，**不限制真子组的动量和**。

本命题使用 t13s 的 [滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[有号图样投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[局部奇读数 (2)](../../20261211-tangent-uniqueness/transport/local.md)、[远磁荷换元 (3)](../../20261211-tangent-uniqueness/transport/charge.md)、[三近一远 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)、[磁谱比较](../pressure.md#输入)。均沿用各稿候选前提。三次插入与 [有色恢复 (2)](../recover.md) 的原信号项类似，本页另需所有单腿在同一紧频带上和变形导数的精确配对。

## 统一非零的三次系数

写 $g(r)^2=K_X(r e_1)$ 为分离二点，$X^{[r]}(x)=X(rx)/g(r)$。这些换单位后的场仍在固定轴距规范的紧族内，且
$$
          c_*(s/r)^\beta\le g(r)/g(s)\le C_*(s/r)^\alpha
         \quad(0<s\le r),\qquad 1/2<\alpha\le\beta<3/4 .
$$
对轴距规范的任一场 $Z$ 记 $\mathcal L_Z$ 为远磁泛函，单位是 $\mathcal L_Z(Z(f))=\int f$。对三窗记
$$
 \begin{aligned}
 A_Z(h_1,h_2,h_3)&=\mathcal L_Z\left(\prod_{j=1}^3 Z(h_j)\right),\\
 P_Z(h)&=A_Z(h,h,h)-3\left(\int h\right)E Z(h)^2 .
 \end{aligned}
$$
存在一枚固定实窗 $h\in\mathcal V$ 及常数 $a_*>0$，使
$$
                          A_Z(h,h,h)\ge a_*                         \tag{4}
$$
对全部上述 $Z$ 同时成立。

先取非负紧支光滑概率窗 $\phi$。由 [三近一远的严格差](../../20261211-tangent-uniqueness/transport/rigidity.md#真实单位下的响应差距)，$P_Z(\phi)\le-c_0<0$ 一致。令 $h_0$ 是在 $0,L e_1,2L e_1$ 平移的三份 $\phi$ 以 $1,1,-2$ 相加。$\int h_0=0$，且 $L\to\infty$ 时
$$
              A_Z(h_0,h_0,h_0)=P_Z(h_0)=-6P_Z(\phi)+o(1).
$$
理由是各系数在 [双团磁荷相加](charge.md#不用已知的特征泛函) 中一致。也可直接展开三次，两个不同中心上 $Z(\phi)^2$ 与 $Z(\phi)$ 的乘积先将平方项中心化，其磁荷趋零，三中心的乘积按三面条件化再用 $C/g_Z(L)$ 的磁荷范数，余项至多 $C g_Z(L)^2$。因此只留下各中心的三次项和平方均值乘另一个单项，合并恰为上述式子，二点交叉项趋零。固定足够大的 $L$。

取光滑紧支实偶截断 $\chi$，在原点附近为一。令 $P_\epsilon$ 为符号 $\chi(p/\epsilon)$ 的乘子。因为 $\widehat h_0(0)=0$，
$$
                  P_\epsilon h_0(x)=\epsilon^4 u_\epsilon(\epsilon x),
                  \qquad (u_\epsilon)_{\epsilon\le1}
                         \text{ 为 Schwartz 有界族}.
$$
故 $A_Z$ 的任何一条腿换为 $P_\epsilon h_0$，其余仍为 $h_0$ 或也作此替换，所得值趋零。在半径 $R=1/\epsilon$ 的单位下将 $u_\epsilon$ 按二幂切片，第 $j$ 片的磁读数任意固定次范数至多 $C_N\epsilon g_Z(R)2^{-jN}$，由二点行和和 Wick。三窗共同支撑上 $\mathcal L_Z$ 的代价至多 $C 2^{j_{\max}\beta}/g_Z(R)$，其中取截断片号的最大值。Hölder 后求和得 $O(\epsilon)$。固定足够小的 $\epsilon$ 后再将 $h_0-P_\epsilon h_0$ 的极高频率光滑截去。这一步在 Schwartz 拓扑收敛，$A_Z$ 在此拓扑一致连续，仍由二幂空间截断和多项式局部范数界。故可取一枚 $h$ 满足 (4)。

## 允许三条腿逐次改变

记 $h_{j,\delta,x}(y)=\delta^{-3}h_j((y-x)/\delta)$，$\mathbf h=(h_1,h_2,h_3)$。对光滑 Schwartz 窗 $f$ 定义
$$
        U_\delta(f;\mathbf h)=\frac1{g(\delta)^2}
                  \int f(x)\prod_{j=1}^3 X(h_{j,\delta,x})\,dx .
$$
则随 $\delta\downarrow0$，
$$
 \boxed{\qquad
   U_\delta(f;\mathbf h)
       = A_{X^{[\delta]}}(\mathbf h)\, X(f)+o(1)
                                  \quad\text{在每个有限阶范数中}.
       \qquad}                                                       \tag{5}
$$
误差对 $\mathbf h$ 的 Schwartz 有界族一致，允许依赖 $\delta$。任意固定有限组 (5) 相乘、再乘固定磁窗的有限积时，余项经 $E$ 或 $T$ 仍趋零。

说明全部范数和支撑的控制。先设 $h_j$ 支在半径 $H\ge1$，上确界均至多一，$f$ 支在半径 $F\ge1$，并允许常数至多按 $H,F$ 的固定幂增长。取一枚紧支光滑概率窗 $\psi$。被积的三次读数除以 $g(\delta)^2$ 后减去
$$
          A_{X^{[\delta]}}(\mathbf h)\,X(\psi_{\delta,x})
$$
所得局部奇读数磁荷为零，因为
$\mathcal L_X(G(X^{[\delta]}))=\mathcal L_{X^{[\delta]}}(G)/g(\delta)$。
其二次范数至多 $C H^C g(\delta)$，由换单位、Wick 与单位尺度的磁荷上界。对于中心距 $d\ge C H\delta$ 的两个这样的余项，协方差至多
$$
                   C H^C g(d)^2(\delta/d)^{2\eta}
$$
由 [局部读数 (2)](../../20261211-tangent-uniqueness/transport/local.md) 的两端条件化。小于此距离时用直接二阶上界，缩小 $\eta>0$ 使 $2\beta+2\eta<3$，增大 $H$ 的固定幂后同样成立。积分两中心即得 (5) 的二次误差 $O_f(H^C\delta^\eta)$，用 $f$ 的一次模连续性把 $\psi_\delta$ 移除。所有常数对 $f$ 只需其固定范数及 $F$ 的多项式界。

为控制 $2m$ 次矩，用 Wick 对 $2m$ 组三点作配对。每个中心属于三枚标签，故至少一条边通往另一中心。去掉自环后的每个连通分量至少有两个顶点，取各分量的生成树后共有至少 $m$ 条边。留下其中任意 $m$ 条，形成森林。其余 $2m$ 条边均用 $C H^C g(\delta)^2$ 上盖，正好支付前面的 $g(\delta)^{-4m}$。留下的边按两中心距 $d$ 用 $C H^C g(d)^2$ 上盖。近处由滑动幂及单窗二阶矩，远处由实际二点上界。逐次从树叶积分，$2\beta<3$ 保证每步有限，故得到一致的任意固定偶次矩上界。此处不要求三正则图有完美匹配。插值遂得 (5) 的全部有限阶。

一般 Schwartz 窗和变化的有界族按二幂空间片展开。这些片的上确界及任意固定阶导数可按任意负幂估计。上两段每项的代价只随相应支撑半径按固定幂增长，所以可一致求和。每个固定片的积分可在各有限阶范数用紧支 Riemann 和逼近，支撑都在半径 $C(F+\delta H)$ 内。有限积用 Hölder。应用 $T$ 只增加 (1) 中最大支撑半径的多项式，仍可一致逐项求和。这证明 (5) 的最后一句。也说明这里没有将一个只在微观球上有界的泛函直接用于非紧支瞬时读数。

## 伸缩与单腿乘子

固定 (4) 的 $h$，写 $U_\delta(f)=U_\delta(f;h,h,h)$，$a_\delta=A_{X^{[\delta]}}(h,h,h)$。将 (3) 用于这些积分的乘积时，先固定 $\delta$ 再作中心积分。每一枚被积的单腿都属于 $\mathcal V$，外权 $f$ 无须避开零频。平移后的各窗的 Schwartz 半范数随中心至多多项式增长，故积分由 (1) 的延拓和测试权的快速尾支付。

对一个三次积分内的三个槽同时求和，$D$ 在该积分上的作用为
$$
     U_\delta(D f)
          +\sum_{j=1}^3 U_\delta(f;h,\ldots,Dh,\ldots,h).           \tag{6}
$$
事实上
$D(h_{\delta,x})=(D h)_{\delta,x}+x\cdot\nabla_x h_{\delta,x}$，
第二项在乘积中相加后对中心变量分部积分即得 $D f$。$g(\delta)$ 是构造测试时固定的标量，求导时不改变。$B$ 在同三槽上的作用是只取 (6) 的和式，把 $Dh$ 换成 $h_\delta^B$，其中
$$
                \widehat h_\delta^B(p)=b(p/\delta)\widehat h(p).
$$
由 (2) 和 $h\in\mathcal V$，当 $\delta$ 足够小时，$h_\delta^B$ 属于同一固定紧频带上的 Schwartz 有界族。因此由 (5)，三槽的 $cD-B$ 总作用等于
$$
         c\,a_\delta X(D f)+e_\delta X(f)+o(1),
       \qquad
         e_\delta=3 A_{X^{[\delta]}}(cDh-h_\delta^B,h,h).           \tag{7}
$$
$e_\delta$ 一致有界。这里没有在不同 $\delta$ 间微分磁荷。

取一列使 $e_\delta/a_\delta\to e$，由 (4) 可行。先在 (3) 中只把两枚宏观测试中的一枚换成三次积分，即对 $U_\delta(f)X(k)$ 使用四阶公式，$f\in\mathcal S$，$k\in\mathcal V$。除以 $a_\delta$，应用 (5)、(7)，得到
$$
 \begin{split}
    T(X(f)X(k))
       &=c\,\mathcal P_2(Df,k)+ e\,\mathcal P_2(f,k)
                       + \mathcal P_2(f,(cD-B)k).
 \end{split}                                                         \tag{8}
$$
当 $f\in\mathcal V$，与 (3) 的原二阶式相减即得
$$
                  \mathcal P_2((B+e I)f,k)=0
                                     \qquad (f,k\in\mathcal V).
$$
非零动量上的二点谱严格正，故光滑符号 $b(p)=-e=:b_0$ 对每个 $p\ne0$ 成立。

最后对 $\prod_{i=1}^n U_\delta(f_i)$ 应用原来的 $3n$ 阶公式，此处全部 $f_i\in\mathcal S$。除以 $a_\delta^n$，再用 (5)、(7)，沿同一列得到
$$
          T\left(\prod_i X(f_i)\right)
             =\sum_i \mathcal P_n(f_1,\ldots,
                          (cD-b_0 I) f_i,\ldots,f_n).
$$
这证明命题。原式即使在零频未给出任何规定，也没有在延拓后留下可调整的零频线性项。
