# 同一重叠的两份预测方差

本页从[有限负指数稿 (6)](dynamics-index.md)抽出一个不需要矩商的比较。**只测非负权，且只测一个方向。** 所用原格输入为[格胞方差单位](mesh.md)、[分离点矩和严格幂界](../fk/defect.md)、全正边界单臂上盖、GKS、GHS 与 Wick。关于实际网格的下列等价条件仍未证明。

## 两层各自知道的重叠

设 $R\ge1$，$k\ge1$ 为整数倍率，$X=X_R,Y=X_{kR}$ 为两层独立格胞场。取任意指定的 $L_R\to\infty$。令 $\Omega_R$ 为边长 $L_R$ 的立方体内全部完整粗格胞的并，$V_R=|\Omega_R|$。记 $w=R^{-3}$，$X_i,Y_i$ 为同一粗胞上的两份平均密度。第二份含 $k^3$ 站的平均。

只选两个嵌套的粗胞合集 $E\subset A\subset\Omega_R$。两层分别按 $e^{X(\mathbf1_A)}$ 和 $e^{Y(\mathbf1_A)}$ 倾斜归一，仍独立。记各自磁化为 $m_X(i),m_Y(i)$，截断二点为 $C_X,C_Y$。在此乘积律下记
$$
 \begin{aligned}
   U_E&=w\sum_{i\subset E} X_i Y_i,\\
   d_{R,k}(A,E)
      &=\operatorname{Var}\big(E[U_E\mid X]\big)
                 -\operatorname{Var}\big(E[U_E\mid Y]\big)\\
      &=\operatorname{Var}\Big(w\sum_{i\subset E} m_Y(i)X_i\Big)
                 -\operatorname{Var}\Big(w\sum_{i\subset E} m_X(i)Y_i\Big),\\
   D(R,k)&=V_R^{-1}\max_{E\subset A\subset\Omega_R}d_{R,k}(A,E).
 \end{aligned}                                                       \tag{1}
$$
这里 $i\subset E$ 表示整格胞在 $E$ 内，期望符号与集合 $E$ 按位置区分。空集也可取。目标只需上盖第一份预测方差超过第二份的量。若写 $P=E[U_E\mid X],Q=E[U_E\mid Y]$，则 $E P=E Q$，$d_{R,k}=\operatorname{Cov}(P-Q,P+Q)$，差项正是按两层磁化配平的读数。

**二分。** 有 $0\le D(R,k)\le C$，常数不依赖盒宽与倍率。对任意两张网格同时趋向 $X_*,Y_*$ 的列有
$$
 \begin{aligned}
    X_*\stackrel{\rm law}=Y_* &\quad\Longrightarrow\quad D(R,k)\to0,\\
    X_*\not\stackrel{\rm law}=Y_* &\quad\Longrightarrow\quad
                                      \liminf D(R,k)>0 .
 \end{aligned}                                                       \tag{2}
$$
所以 C 等价于
$$
                 \boxed{\ \liminf_{R\to\infty}\limsup_{k\to\infty}
                                  D(R,k)=0.\ }                     \tag{3}
$$
全律唯一时外层也可取上极限，内层可取全部倍率的上确界。逆向只沿一条外层成功列取粗格极限，任意细格极限都能通过[取整](dynamics-ratio.md)沿足够大倍率实现。由 (2) 它们都等于这枚粗格极限。

## 只在固定盒上判别

下暂以 $X,Y$ 表任意两枚实际切线，记 $m_Z^h,C_Z^h$ 为正源 $h$ 下磁化和截断二点，$K_Z$ 为零场二点。对非负紧支光滑 $0\le g\le h\le1$ 取
$$
        d(h,g)= C_X^h[g m_Y^h,g m_Y^h]-C_Y^h[g m_X^h,g m_X^h].
$$
若所有这样的 $d(h,g)\le0$，则 $X,Y$ 同律。证明不需要先知道任一层尺度协变。

取任意非零非负紧支光滑 $f$ 和 $h=tf$，$t>0$ 充分小。缩放 $g$ 不影响二次型符号，故可测试一切支在 $\{f>0\}$ 内的非负紧支光滑函数。由[正源展开](dynamics-source.md)，在固定盒内
$$
     m_Z^{tf}=t K_Zf+O(t^3),\qquad C_Z^{tf}=K_Z+O(t^2) .
$$
$K_Z f$ 有正下界。可将测试除以连续的 $m_X^{tf}$，再用有界逼近，将测试扩到 $u=f$。即对每个上述测试 $u$ 及 $f$ 有
$$
           C_Y^{tf}[u,u]\ge C_X^{tf}[r_t u,r_t u],\qquad
                         r_t=\frac{m_Y^{tf}}{m_X^{tf}}.              \tag{4}
$$
取 $u=f$ 并令 $t\downarrow0$，[有限负指数稿 (6) 后的 Cauchy 论证](dynamics-index.md)仅用此一个方向，得到 $K_Y[f,f]\le K_X[f,f]$。高斯参考窗规范遂给 $K_X=K_Y=:K$。

现在 $r_t\le1$ 在 $\{f>0\}$ 上成立。否则在 $r_t>1+\delta$ 的邻域内取缩向内点的非负概率光滑窗 $u$，由 FKG 和 (4) 得
$$
     K[u,u]+O(t^2)\ge(1+\delta)^2\big(K[u,u]+O(t^2)\big) .
$$
但窗口缩小时 $K[u,u]\to\infty$。两处余量对这些概率窗一致，来自 GHS、GKS 给出的 $0\le K-C_Z^{tf}\le m_Z^{tf}\otimes m_Z^{tf}$。

令 $F(t)=\log E e^{tY(f)}-\log E e^{tX(f)}$。于是 $F'(t)\le0$。另一方面，由 (4)、协方差半正定性及 GHS，
$$
 \begin{aligned}
 F''(t)
 &\ge C_X^{tf}[r_t f,r_t f]-C_X^{tf}[f,f]\\
 &\ge 2 C_X^{tf}[(r_t-1)f,f]\\
 &\ge \frac2t\int (r_t-1) f m_X^{tf}
    =\frac2t F'(t).
 \end{aligned}                                                       \tag{5}
$$
第三行使用 $C_X^{tf}f\le m_X^{tf}/t$ 和 $(r_t-1)f\le0$。因此 $F'(t)/t^2$ 非减。零场对称与共同二点使 $F'(t)=O(t^3)$，从零出发只能有 $F'(t)=0$。解析性与极化给出全律相同。这个证明只用 (4) 对源窗自身及局部非负概率窗成立，无需高阶首差的核展开。

## 任意大盒上的一致局部化

以下允许格胞源和探针为任意 $0\le g\le h\le1$，盒外置零。两层各自的方差仍按 (1) 计算，把 $\mathbf1_E$ 换成 $g$。在任一层写 $C^h,m^h$，核作用带格胞权 $w$。固定 $s\ge2$，令 $h_0$ 只保留距目标格胞 $i$ 至多 $s$ 的部分，$h_1=h-h_0$。则
$$
 \begin{aligned}
   0\le m^h(i)&\le C,\qquad
                 (C^h h)(i)\le m^h(i),\\
   0\le(C^h h_1)(i)&\le m^h(i)-m^{h_0}(i)
                   \le m^{h_1}(i)\le C s^{-\alpha},
                     \qquad \alpha>1/2 .                            \tag{6}
 \end{aligned}
$$
GHS 沿直线积分给前两列比较，最后一项由在距 $s/2$ 处钉全正的单臂上盖和严格幂界得到，在粗胞上取平均无损。首行磁化的统一上界只需在第二行取 $s=2$，近源由零场二点行和在固定盒内一致有界。故两份方差各至多 $C V_R$，且距大于 $s$ 的交叉项每单位体积至多 $C s^{-\alpha}$。若只改变距一个固定盒大于 $s$ 的源，先与截断源比较，盒内磁化与截断二点的误差也都是 $O(s^{-\alpha})$。后一项由[单源稿 (4)](dynamics-source.md)在磁化有界时推出。这些估计无需大强度质量隙。

在固定物理盒内，若两网格收敛到同一切线，则对任意共同的局部有界非负源，磁化差和分离点的二点差一致趋零。支持盒位置可随网格变化，用粗格平移把中心移回有界域即可。为说明源的一致性，若有反例，取源的弱星收敛子列。指数展开后，固定阶的核由[分离点矩](../fk/defect.md)在互异位置的紧集上一致收敛，源乘积的收敛足以积分这些核，碰撞小邻域用 Wick 及 $4b<3$ 一致略去。配对数除以阶乘可和，给出同一极限。取整个粗胞平均不改变分离点结论。对有界盒内任意有界源定义切线倾斜时也可用同一逼近。

由此证明 (2) 第一行。先按 (6) 丢去间距超过 $s$ 的交叉项。间距小于 $\epsilon$ 的部分每单位体积用二点可积包络上盖于 $C(\epsilon+R^{-1})^{3-2b}$，包括同胞项，对细层也直接用粗胞双平均。余下固定距离区间的磁化与二点差一致趋零，先将两个格胞之外很远的源按 (6) 截掉再用上一段即可。最后令 $\epsilon\downarrow0,s\to\infty$。

## 两个集合已经足够

两条切线不同时，由 (4)–(5) 存在固定窗 $h,g$ 使 $d(h,g)=d_*>0$。在一枚固定的盒中可用嵌套粗胞合集 $E_R\subset A_R$ 使
$$
                 \mathbf1_{A_R}\to h,\qquad \mathbf1_{E_R}\to g
$$
弱星收敛。例如分成边长约 $R^{-1/2}$ 的格块，按两种积分比例向下取整选择嵌套的子集，余下边角忽略。上一节的固定盒传递对两层各自成立，分离时一致，近对角有统一可积上盖。故单盒中 (1) 的方差差趋于 $d_*$。

现将这枚固定盒按粗格平移，在 $\Omega_R$ 内以充分大的固定间隔 $s$ 放置 $N\ge c_s V_R$ 个副本。各盒内施加各自的 $\mathbf1_{A_R}$，探针取 $\mathbf1_{E_R}$，最后分别取并集。由 (6)，一盒内的方差差与单盒比较只花 $O_{h,g}(s^{-\alpha})$，先控制磁化、截断二点，再用盒内行和。该盒与全部别盒的交叉项之和也只花 $O_{h,g}(s^{-\alpha})$，因为 $E_R\subset A_R$ 可直接用 (6) 的 $C^h h_1$。常数均与副本数无关。先取 $s$ 足够大，再令网格趋细，便有 $d_{R,k}(A,E)\ge N d_*/2$，给出 (2) 第二行。

## 谱量也有体密度二分

固定 $A$，在粗胞指标上定义
$$
  T_A=w\,\mathbf1_A
        \big(\operatorname{diag}(m_Y) C_X\operatorname{diag}(m_Y)
             -\operatorname{diag}(m_X) C_Y\operatorname{diag}(m_X)\big)
          \mathbf1_A,                                               \tag{7}
$$
两端的指示为对角矩阵。由 (6)，$\|T_A\|_{\rm op}\le C$。同律时
$$
                 \sup_A V_R^{-1}\|T_A\|_{\rm HS}^2\to0 .
$$
按 (2) 第一行的分割证明，近对角改用幂 $3-4b>0$，远对用 (6) 的行和乘统一的远距核上盖。异律时，上一节的 $A$ 使 $T_A$ 至少有 $c V_R$ 枚本征值大于 $c$。确实以每一处 $E_R$ 的归一化指示为一组正交向量，每份局部二次型大于正常数，全部异处项的绝对行和可随 $s$ 增大压到这个常数的一半。对这个子空间用极小极大原理。故 (3) 中也可将 $D$ 换成正谱平方和除以物理体积后在 $A$ 上的最大值。

[单向矩商](dynamics-index.md)不需要在所有源上取最大值，本页允许体积次阶的总误差，并把实际测试降到两枚嵌套集合。尚缺一种机制在格上提供 (3)。

## 一枚根分量触鬼的比较

在 (1) 的同一试验中，还可把两层的空间权分开。记
$$
    a_Z=E Z(\mathbf1_E),\qquad v_Z=\operatorname{Var} Z(\mathbf1_E),
$$
期望与方差都用本层的 $\mathbf1_A$ 正场。将 $D(R,k)$ 换成
$$
    D_*(R,k)=V_R^{-3}\max_{E\subset A\subset\Omega_R}
                           [v_X a_Y^2-v_Y a_X^2]                   \tag{8}
$$
仍有 (2)–(3)。体积幂改成三，因为每个均值及方差分别为体积阶。这里每一层的 $Z(\mathbf1_E)$ 都是本层自旋在该物理集内直接求和乘单站单位。

在有限自由图上，令 $b_Z=v_Z+a_Z^2$，在 $E$ 内取两个有序物理站 $i,j$，允许重复，权重正比于场中的未中心化二点 $E\sigma_i\sigma_j$。加场鬼点后抽取源为 $ij,\varnothing$ 的两份独立电流。记 $\rho_Z$ 为含这两个标的并图分量触鬼的概率。按[删鬼换源式 (4)](../field/positive-field.md)前后的计数，
$$
           \rho_Z=\frac{a_Z^2}{b_Z},\qquad
             v_X a_Y^2-v_Y a_X^2=b_X b_Y(\rho_Y-\rho_X).            \tag{9}
$$
只在 $E$ 非空时使用比值。另一种计数取单份增广无源电流，$N_E$ 为物理端在 $E$ 的鬼边重数总和。把这些边强乘以 $z$ 并在 $z=1$ 求导有 $E N_E=a_Z$，$E[N_E(N_E-1)]=b_Z$。这些等式可由有限体耗尽传递。

只需补证切线上的分离。设对每个非负源 $h\le1$ 和每个 $0\le g\le h$，用 $Z(g)$ 代替 $Z(\mathbf1_E)$ 读出的 $v_X a_Y^2-v_Y a_X^2$ 均非正。取 $h=tf$，在 $g=tf$ 的式子中将测试共同除以 $t$，记 $M_Z(t)=E_{tf} Z(f)$，得到
$$
               \frac{M_X'(t)}{M_X(t)^2}
                    \le\frac{M_Y'(t)}{M_Y(t)^2}.                    \tag{10}
$$
乘以 $t^2$ 后送零点给 $K_X[f,f]\ge K_Y[f,f]$，由高斯规范恢复共同二点。此时 $1/M_X(t)-1/M_Y(t)=O(t)$，按 (10) 这份差非减，故 $M_X(t)\le M_Y(t)$。另一方面，令 $g$ 为集中到 $\{f>0\}$ 中一点的非负概率光滑窗乘充分小的数。共同乘数可以约去。按 (4) 后的近对角论证，两层方差趋于无穷而比值趋一，两份均值趋于各自点磁化，故 $m_Y^{tf}\le m_X^{tf}$ 在 $\{f>0\}$ 上成立。积分得 $M_Y(t)\le M_X(t)$。于是压力沿每一正射线相同，给出全律。

不同律时将这枚严格正判别的 $h,g$ 按前文以嵌套集合逼近。远隔复制 $N$ 次后，各个 $v_Z/N,a_Z/N$ 均可按 (6) 逼近相应的单盒值，(8) 分子遂有 $cN^3$ 下盖。同律时在 (6) 的分割中直接分别比较 $v_Z/V_R,a_Z/V_R$，即得上盖。与[单掩码的多标计数](dynamics-current.md)相比，(8) 只用单位正场，保留两个嵌套集合。式 (9) 在原格上的所需单向控制仍未得到。
