# 从连续负洞容量到整个磁场律

**ising-c4-05，候选条件证明。** 采用[正壁分离核](boundary.md)、[单位有限性](unit.md)、[零时片](trace.md)、[双曲半平面定位](interior.md)、[位移子代数](subnet.md)及其全部候选输入。特别需要对所比较的每一条实际磁切线采用尺度律与 t13t 特殊共形提升。这里不用[微观反演](dig.md)的单格差分。

## 结论

设两条有尺度律的实际磁切线 $X,Y$ 的正壁位移在所有互异位置有同样的各阶普通矩。则 $X,Y$ 的原零场体磁律在轴距一规范下相同，维数也相同。其核心是
$$
           \boxed{\qquad\mathcal V=\mathcal H.\qquad}               \tag{1}
$$
$\mathcal H$ 为开上半空间体场在全正壁下的零时片 Hilbert 空间，$\mathcal V$ 只用边界位移的正欧氏时间乘积生成，见[位移稿](subnet.md)。

因此在上述条件稿的输入下，Comparator C 与以下两条件同时成立等价。

* 全部实际磁切线都有各自的尺度律。
* 对每个固定非负紧支 Lipschitz 深度 $a$，$R^{-3} B(a_R)$ 在 $R\to\infty$ 时有唯一极限，$a_R(i)=\lfloor R a(i/R)\rfloor$。也可换成相同类的正柱容量。

必要性由归一化切线唯一时的相似变换、[洞底稿 (1)–(7b)](mouth.md)及紧性。充分性由实际切线族连通和[单位有限性 (1)](unit.md)先得上述全阶矩相等，再用本页及[方差单位换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。注意没有由两条件中的任一项推出另一项。对可能不连通的一组有尺度律、同负洞容量切线，本页还给出该组至多有有限多个不同的归一体磁律。

## 小片的磁方向

沿[零时片](trace.md)的记号，在 $\Pi$ 内取 $y=(x,z)$，在以下局部估计中 $y$ 限于任一内部紧集。令 $\psi$ 为单位圆盘内非负光滑概率窗，$\psi_{h,y}$ 以 $y$ 为心、半宽 $hz$、质量一。$M_{h,y}$ 表乘以全正壁的这枚磁迹减去其期望。记 $T_s=e^{-sH}$，$s>0$ 固定。若 $B$ 是 $\mathcal M(D_{2hz}(y))$ 中的中心化自伴元，则有一数 $\alpha_{h,y}$，使对所有 $G\in L^2(\pi)$，
$$
 \begin{aligned}
   |\alpha_{h,y}| &\le C h^\Delta\|B\|,\\
   |\langle T_sG,B\Omega-\alpha_{h,y}M_{h,y}\Omega\rangle|
       &\le C_s h^{\Delta+\gamma}\|B\|\,\|G\|_2 .                   \tag{2}
 \end{aligned}
$$
在任意给定的 $s\ge s_0>0$ 范围可用同一系数，常数依 $s_0$。证明采用 t13v [两楔选择 (2)、(4)](../../20261211-ising-kac-fold/modular/selection.md)的短距方法，核对正壁的变化。

由[零时片 (5)](trace.md)，左侧第一配对是一个内盒读数 $W_B$ 与时间 $s$ 片测试的配对，$E_+W_B=0$，$\|W_B\|_\infty\le C\|B\|$。在内盒外取半径 $d>0$ 的清洁盒，不碰物理壁和时间 $s_0$ 片。给定此外壁，内部与全格原无场模型在同一外壁下的条件核一致。用 t13s [有号图样投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)，内读数对外界的中心化预测为其全格磁荷乘中心自旋的中心化预测，加上 $O_d(h^{\Delta+\gamma})$ 乘内读数一次范数的误差。在格上更明确地，对任意有界 $W$ 有
$$
  \operatorname{Cov}_+(W,G)=
         \ell(W)\operatorname{Cov}_+(\sigma_{y_R},G)
       +O_d\big((g_{\lfloor d R\rfloor}/g_{\lfloor C hR\rfloor})
                h^\gamma E_0|W|\,E_+|G|\big) .
$$
这里 $E_0$ 是无壁原格，$y_R$ 为 $y$ 的最近站。选择 $d$ 小于固定余量。磁迹窗的格版未中心化时磁荷为 $g_R^{-1}$，以格胞面积积分取精确质量一。减常数不改磁荷。格上 $\ell(W)$ 乘 $g_R$ 的绝对值至多 $C g_R/g_{\lfloor C hR\rfloor}\|W\|_\infty$，而磁窗的一阶绝对矩至多 $C g_{\lfloor C hR\rfloor}/g_R$。两次相减，固定 $h$ 送格极限，尺度律使上述磁化比给出 (2)。先对有界内柱函数和有限组外柱测试取系数聚值，再用统一上盖、[内部等价性](trace.md)、可数稠密外测试和内读数的有界逼近得到一般 (2)。无需为所有 $y$ 同时选择可测的 $W_B$ 或 $\alpha_{h,y}$。

还需一枚位移锚。令
$$
       v_y=[D(x,\tau=z)]\in\mathcal V ,
              \qquad v_y=T_{z/2}[D(x,\tau=z/2)] .
$$
它同 $M_{h,y}$ 的配对有
$$
        c\le \langle v_y,M_{h,y}\Omega\rangle\le C,\qquad
        \langle v_y,M_{h,y}\Omega\rangle
             =z^{-3-\Delta}\langle v_{(0,1)},M_{h,(0,1)}\Omega\rangle .
                                                                       \tag{3}
$$
界仍在任意固定内部紧集上，$h$ 足够小。用[位移稿 (2)–(3)](subnet.md)的线性小磁窗逼近 $v_y$，先在 $(0,1)$ 计算。对宽 $\epsilon$ 的壁旁磁窗和 $h$ 宽的内窗，原格上两处相隔 $\asymp R$，高度分别为 $\asymp\epsilon R$ 与 $\asymp R$。由[正壁 (1)](../positive.md)，格距极限后的协方差与 $\epsilon^{3-\Delta}$ 可比，常数与 $h,\epsilon$ 无关。这恰是壁旁窗的位移单位，故得到正下盖和上盖。平移及同步伸缩给第二式。这里位移插入的时间为 $z$，不是在 $M_{h,y}$ 所在时间面上取两个分布的同点积。

## 正壁位移生成整个空间

令 $P$ 为 $\mathcal V$ 的正交投影。对一枚内盘 $K$ 中的任意有界乘法 $A$，将[位移稿 (6)](subnet.md)的保持真空条件期望分别搬到严格包含 $K$ 的所有双曲半平面。所得算子 $\mathbb E_S(A)$ 均有同一真空向量 $P A\Omega$，范数至多 $\|A\|$，并与 $P$ 对易。由[内部定位 (5)](interior.md)，它们是一枚算子 $\widehat A$，且
$$
       \widehat A\Omega=P A\Omega,\qquad
       \widehat A\in\mathcal M(O)\quad(K\subset O\text{ 开}).
                                                                       \tag{4}
$$
特别它与 $K$ 外的局部片乘法对易。$A$ 自伴或中心化时也保持相应性质。

将 $M_{h,y}$ 截至 $\pm h^{-\Delta}\log(1/h)$ 再中心化，得 $A$。由内部等价性和无壁 Wick 界，真空向量误差小于任意固定正幂的 $h$，常数在 $y$ 紧集上一致。以 $B=\widehat A$ 用 (2)。用 (3) 的 $v_y$ 作外端，因 $P v_y=v_y$ 及 (4)，得到
$$
                     \alpha_{h,y}=1+O(h^\gamma\log(1/h)).
$$
必要时取 (2) 的 $s_0$ 同时小于锚的半个时间与其他待测间距。于是对每个 $s>0$，
$$
          \langle T_s G,(P-I)M_{h,y}\Omega\rangle=o(1)\|G\|_2 .
$$
此处 $M_{h,y}$ 与任意固定正时间测试的配对一致有界。可由同一清洁盒预测得到，因每个点的条件磁化除以 $g_R$ 在该盒内为 $O_d(1)$。误差在紧集上一致。对 $y$ 乘任意内部光滑紧支面窗再积分，$\int f(y)\psi_{h,y}(\cdot)\,d^2y\to f$ 在同一内部紧集上一致成立。具体对 $y\mapsto y+hz\,\omega$ 换元，Jacobian 为 $1+O(h)$，$\omega$ 在单位圆盘内。由局部迹二点界，积分后的磁乘法在真空上二次收敛。$T_s$ 值域稠密，故全部线性磁迹真空向量属于 $\mathcal V$。

还要把线性推广到多项式。取支撑在两两正距内部小盘的磁迹乘积。在 $p-1$ 枚磁迹乘法之积 $T$ 上假设 $T\Omega\in\mathcal V$，另一个磁迹乘法记为 $M$。把 $M$ 截至 $\pm n$ 得 $A_n$。由 (4)，$\widehat A_n T\Omega\in\mathcal V$，且
$$
                \widehat A_n T\Omega=T\widehat A_n\Omega
                                     \longrightarrow TM\Omega .
$$
确实 $\widehat A_n$ 与 $T$ 的谱投影对易。在 $|T|\le n$ 部分用 $n\|(\widehat A_n-M)\Omega\|\to0$，因为 $P M\Omega=M\Omega$ 且有任意高阶截断界。在 $|T|>n$ 用 $n\|\mathbf1_{|T|>n}T\Omega\|\to0$ 和 $TM\Omega$ 二次可积。由归纳得一切分离磁乘积均在 $\mathcal V$。一般磁多项式用细分割去掉同胞及相邻胞组合，二次误差趋零。无壁场由 Wick 与面核局部可积直接支配，正壁在每个固定内部紧集上由局部等价性传递。分离小胞可用内部小盘分割和光滑逼近。片磁多项式稠密，得到 (1)。

## 比较两条切线

由分离点普通矩相同，两边的径向 $D$ 表真空向量对应，内积由球反演给出。由 (1) 得保真空酉 $V:\mathcal H_X\to\mathcal H_Y$。它交织 $T_s$、保持零时片的全部空间共形运动以及[位移稿](subnet.md)的闭包与推进，故对应 $\mathcal A(S)$ 在每个选定实现下的代数。若 $A$ 是 $X$ 的局部有界乘法，则 $V A V^*$ 同时在 $Y$ 的全部相应半平面代数中。由[内部定位 (5)](interior.md)，它在任一略大盘中为 $\mathcal M_Y$ 的算子。反向同样成立。

设 $\Delta_X\le\Delta_Y$。将 $X$ 的居中 $M^X_{h,y}$ 如前截断后以 $V$ 送到 $Y$，再用 $Y$ 的 (2)。若严格小于，系数至多 $C h^{\Delta_Y-\Delta_X}\log(1/h)\to0$，与 (3) 及 $Vv_y^X=v_y^Y$ 矛盾。故两维数相同。再按 (3) 在 $y=(0,1)$ 取一列 $h\downarrow0$ 使锚配对之比趋于 $\alpha>0$，由第二式同一比例随 $y$ 变化不变。于是 (2) 的系数沿该列一致趋于 $\alpha$。同样积分后，
$$
         V (M_X(f)-E M_X(f))\Omega
                  =\alpha (M_Y(f)-E M_Y(f))\Omega
                     \quad(f\in C_c^\infty(\Pi)).                   \tag{5}
$$
这里 $M_X,M_Y$ 表正壁零时片的未中心化磁迹乘法。

取支撑分离的内部磁窗。任一 $V M_X(f)V^*$ 的有界谱函数都在略大盘的 $\mathcal M_Y$ 中，与其它盘的 $M_Y$ 谱函数对易。故任取每盘的 $X$ 像或 $Y$ 原乘法，所有选定算子均强对易。真空对全部混合乘积矩可用共同谱测度下的 Hölder 上盖。依 (5) 逐枚换真空向量，得到两边正壁迹的中心化混合矩相差 $\alpha$ 的相应次幂。再去掉位置分离的限制，方法同上。

最后把测试沿 $z$ 水平片内的高度方向同时移至无穷。此处只使用两边各自的正壁律在固定有界内区域远离壁时趋于对应无壁律。由全格[分离记录 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)，任意这样的格区域边际在指定整面全正后对原律的密度比一致趋一。先对有限钉再用远边界影响消失，继而传到磁迹矩即可。正壁中心化在极限中还原零场。由此得整面无壁线性磁迹律仅差 $\alpha$。按 t13s [单面重建](../../20261211-tangent-uniqueness/fk/single.md)及其输入，整场也仅差同一倍数。轴距一规范给 $\alpha=1$。

这个反演的作用范围为有尺度律的实际切线。跨尺度的同容量尚未由本证明给出。
