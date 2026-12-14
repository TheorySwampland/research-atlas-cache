# 将三球严格单调量推过局部信息门槛，包括共振维数 $3/2$

## 1　实轴任意剂量的结论

采用[逐层搬移](uvsphereblock.md)、[配对整函数](uvspherepair.md)、[球壁核](uvspherewall.md)及所列候选前提。都在实际固定端 $Q$ 上进行，取任意非零实系数表 $v$，磁偶初级标量维数 $1<k_a\le h<2$，$p_a=3-k_a$。以下是纸面候选，**不额外假设有某条真实临界轨道由该表生成**。若能将实际运动辨认为此类作用，则下面的伸缩即为其系数的真实伸缩。

在单位三球 $\mathbb S^3$ 上用弦长 $|z-w|$ 和标准体积 $dz$，$V=2\pi^2$。置
$$
 \begin{gathered}
    I(k)=\int_{\mathbb S^3\times\mathbb S^3}
               (1-z\cdot w)|z-w|^{-2k}dz\,dw ,\qquad
       \delta_s v=(s^{p_a}v_a)_a,\qquad D=s\partial_s,\\
    R_k(s)=
      \begin{cases}
       \displaystyle \frac{(3-k) I(k)}{2(3-2k)}s^{2(3-k)},
                                             &k\ne 3/2,\\[2mm]
       \displaystyle \frac{(3-k)^2 I(k)}3\,s^3\log s + c_* s^3,
                                             &k=3/2 ,
      \end{cases}\\
    F_v(s)=\log Z_{\mathbb S^3}(\delta_s v)+\sum_a v_a^2 R_{k_a}(s).
 \end{gathered}
$$
$c_*$ 是固定有限常数，在[平直压力稿](uvspherelocal.md)选定体积约定。$I(k)$ 在 $k<5/2$ 都可积，这里构造 $Z$ 的前提为 $k<2$。$s>0$ 时 $F_v$ 实解析，且
$$
 \boxed{\begin{aligned}
        D(D-3) F_v(s)&=B_v(s)>0,\\
        B_v(s)&=\int(1-z\cdot w)\,C_s(z,w)\,dz\,dw ,\\
        D\left(\frac{D F_v(s)}{s^3}\right)&=\frac{B_v(s)}{s^3}.
 \end{aligned}}                                                     \tag{1}
$$
$C_s$ 是 $\sum_a p_a s^{p_a}v_a\mathcal O_a$ 在该球上作用后的**分离**连通二点，定义见下节。小剂量边界为
$$
       \lim_{s\downarrow0} s^{-3} D F_v(s)=
          \begin{cases}
             0,&\max_{v_a\ne0} k_a<3/2,\\
             -\infty,&\max_{v_a\ne0} k_a\ge3/2.
          \end{cases}                                                \tag{2}
$$
大剂量端有有限极限，与平直压力的关系见[局部改动与体积公式](uvspherelocal.md)。因此在跨越 $3/2$ 时，严格符号仍在，但从零开始的总量预算真实发散，不能原封不动地移植[低场三球稿](tracebalancesphere.md)的归一化。

## 2　先作减法，再用共形 Ward

$Z$ 指[配对稿 (1)](uvspherepair.md)扣除整份方差后的球上配分，不等于未减积分的指数期望。精确共形恒等式为
$$
          Z(f)= Z((\lambda^{p_a}f_a\circ\phi)_a),
$$
$\phi$ 为三球共形自同构，$\lambda$ 为局部长度因子。确实在该稿 (2) 的互离位置核上，各插入及每个收缩对按同样的初级因子变换，逐阶可积，不需在对角线上延拓分离协方差。取常数 $f=\delta_s v$，$L=\log Z$，$T_a=p_a f_a$，$U_a=p_a^2 f_a$，则
$$
        D L=L'[T],\qquad D^2 L=L'[U]+L''[T,T].
$$
把 $\lambda$ 取为 $(\cosh t+z_i\sinh t)^{-1}$。对四个 $i$ 分别在 $t=0$ 求二阶再相加，得
$$
      0=L'[U]-3L'[T]+\sum_{i=1}^4 L''[z_iT,z_i T].
$$
故
$$
    D(D-3)L=\int(1-z\cdot w) H_s(z,w)\,dz\,dw,\quad
          H_s(z,w)=\sum_{a,b}T_a T_b H_f(z,a;w,b),
$$
其中 $H_f$ 是[配对稿 (7)](uvspherepair.md)的二阶核，属于 $L^{1+\eta}$。在互离位置定义
$$
              C_s(z,w)=H_s(z,w)+\sum_a T_a^2 |z-w|^{-2k_a}.
$$
加回后一项本来不可逐份积分。这里两谐波的差先给出了 $1-z\cdot w=|z-w|^2/2$。用
$D(D-3)R_k(s)=(3-k)^2 I(k)s^{2(3-k)}$，得到 (1) 前两项的等号。

## 3　分离协方差正性和严格性

给定三球的一张大二球面，取实测试只支在正半且距面正距。在截断 $\epsilon$ 时将背景删去距面 $2\epsilon$ 内的中心。剩余作用分为关于该面互为反射的两半，半内只读自己一侧磁资料，故倾斜仍具反射正性。这由 $Q$ 的球面反射正性或条件于该面后两侧相互独立且镜像同律得到。正侧积分测试减去本身均值，与负侧镜像配对，得非负协方差。按配对稿的二阶微分极限，删带不影响分离极限，故
$$
      \int g(z)g(\theta w) C_s(z,w)\,dz\,dw\ge0
$$
对于任一上述实测试及相应反射 $\theta$ 成立。任取有正距离的两个同半径球帽，其半径小于两中心距离的一半，将中心互换的正交镜射满足要求。由球帽平均及分离区域的 Lebesgue 微分，$C_s\ge0$ 几乎处处。

若存在 $v_a\ne0$ 且 $k_a\ge3/2$，非负和 $\sum_a T_a^2|z-w|^{-2k_a}$ 在对角线附近不属于 $L^1$，而 $H_s\in L^1$。故不能在分离位置几乎处处相消，$B_v(s)>0$。这一次严格性恰由奇异性提供。

若全部非零方向低于 $3/2$，有
$$
       I(k)=\frac{3-2k}{3-k}\int |z-w|^{-2k}\,dz\,dw.
$$
由设 $u=(1-z\cdot w)/2$ 的 Beta 积分直接得到。故 $R_k$ 正好加回无截断的原始方差一半。此时小球外预测的积分强收敛且有全部实指数矩的一致上盖，由[低场积分](entropyjumpaction.md)的二幂壳分色得到，$F_v$ 就是[低场三球稿](tracebalancesphere.md)的真实对数配分。该稿第 3 节的正方差论证逐字适用于任意非零表，见[压力体第 1 节](tracebalanceconvex.md)，故同样严格。

最后 $L$ 从总次数三开始，$DL=O_v(s^{3\min p_a})=o(s^3)$。最高能量的 $R_k$ 给出 (2)。临界值 $k=3/2$ 时对数项系数 $(3-k)^2I(k)/3=2\pi V$，由同一角积分或从低侧取留数得到。$s^3$ 常数不影响 (1)。因此对全实剂量 $s_1<s_2$ 有
$$
       \int_{s_1}^{s_2} B_v(s)\frac{ds}{s^4}
         =s_2^{-3}DF_v(s_2)-s_1^{-3}DF_v(s_1)>0 .
$$
若存在共振项，换起点 $\delta_a v$ 时 $F_{\delta_a v}(s)$ 与 $F_v(as)$ 相差一份 $s^3$ 项，故判号和此差分预算只按整体正倍率换单位。


