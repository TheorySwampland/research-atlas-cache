# 加入内壁的真实条件得分与三半处的精确系数

目标是计算在有限分辨率下还能从一枚原有胞内多读出多少关于伸缩的信息。设 $X$ 是题定模型的非固定实际切线，属于[单面阈值](planethreshold.md)的快速支。本页主要处理
$$
              3/2\le d<2,\qquad a=3-d,\quad 1<a\le3/2 .
$$
这是完整体场局部奇异、单面局部等价的区间。采用 t16w [首能级](../../20261211-conformal-locality/escape/level.md)、[短距极限 (1)–(3)](../../20261211-conformal-locality/escape/limit.md)、[有限组面](../../20261211-conformal-locality/escape/trace/screen.md)、[真面得分](../../20261211-conformal-locality/escape/trace/score.md)和[体重叠第 3–4 节](entropy.md)的候选输入。保留相应前提，不声称这一分支已在原格实现。

以固定的短距磁幅匹配 $X$ 和其短距固定端 $Q$。令 $P_s$ 为 $e^{s\Delta}X(e^s\,\cdot)$ 的律，$P_{-\infty}=Q$。写 $Y\ne0$ 为反向首态，$O_Y$ 为在 $Q$ 中归一到 $\langle O_Y(x)O_Y(0)\rangle=\|Y\|^2|x|^{-2d}$ 的标量插入，$\Theta_s(x)=e^{3s}\Theta_X(e^s x)$。$D=(0,1)^3$，$\mathcal C$ 是读全部胞壁磁迹的资料，$\mathcal G_b$ 另加按各轴 $b$ 等分的全部内壁，$b\ge2$ 为任意整数。定义
$$
     I_s^\mathcal A=\int_D \Pi_\mathcal A^{P_s}\Theta_s(x)\,dx,\qquad
     I_Q^\mathcal A=\int_D \Pi_\mathcal A^Q O_Y(x)\,dx,\quad
                      \mathcal A=\mathcal C,\mathcal G_b .
$$
含义是先避开所读面再取二次极限。以下没有在 $d\ge3/2$ 使用未作投影的体场积分。

## 1　结论

所有有限张有界坐标矩形上的联合真迹律在 $P_s$ 与 $Q$ 下相互绝对连续。令 $p_s^\mathcal A$ 为在 $\mathcal A$ 上对 $Q$ 的密度，$H_s^\mathcal A$ 为关于 $s$ 的得分。则
$$
 \begin{split}
 U_{s,b}&=e^{-as}(H_s^{\mathcal G_b}-H_s^\mathcal C)
           =e^{-as}(I_s^{\mathcal G_b}-I_s^\mathcal C),\\
 U_b&=I_Q^{\mathcal G_b}-I_Q^\mathcal C,\\
 \boxed{\qquad
       \sqrt{p_s^{\mathcal G_b}}\,U_{s,b}
               \longrightarrow U_b\qquad\text{于 }L^2(Q),\quad s\to-\infty .
       \qquad}                                                     \tag{1}
 \end{split}
$$
得分取投影代表，作为概率导数只需几乎处处有意义。$U_b$ 在给定 $\mathcal C$ 后中心化。记 $c_b=E_Q U_b^2$。存在与 $b$ 无关的 $c_{Q,Y}>0$ 使
$$
     \boxed{\quad
     c_b=\begin{cases}
         c_{Q,Y}(b^{2d-3}-1),& 3/2<d<2,\\
         4\pi\|Y\|^2\log b,& d=3/2 .
     \end{cases}\quad}                                             \tag{2}
$$
特别在三半端点，每个对数长度区间在单位体积贡献相同的首阶条件信息，系数只用分离二点即可读出。第 5 节还给小参数的条件 Hellinger 估计，供[细分树](mesh.md)处理无穷多次观察。

## 2　有限组面的等价

对两份匹配的律，t16w 有限组面稿 (1) 给出固定片数、直径至多 $r$ 的资料间 Hellinger 距离 $O(r^\nu)$，其中 $1<\nu<\min(a,2\alpha)$，$1/2<\alpha$ 是磁滑动幂下界指数。这给两边奇异质量 $O(r^{2\nu})$。

使用 t16w [重叠剪开 (4)](../../20261211-conformal-locality/escape/trace/equivalence.md)。这里给出对相交片如何用。给定有限组共同矩形的迹，两份互有正距的差区域的条件联合律与两份条件边际的积双向可比，常数可依赖于此次几何。理由按 t13s [两个条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)，先使用共同矩形上的固定强度高斯报告。给出报告后，格点模型只是有共同实场的模型，固定正距两端的条件赔率有共同界。t13s [固定面报告 (1)–(3)](../../20261211-tangent-uniqueness/fk/trace.md)允许有限张坐标方片，交线只计一次，故对距共同组有正距的体柱函数及乘积可将条件均值传到场。再用布朗历史把强度送到无穷；从差区域内部先离开交线及边界，取薄体窗恢复真迹，再穷尽到全区域。交线和边缘的面积为零，由平面二点可积不增加资料。若需矩形，只须按该报告证明在固定矩形上分割，或先取有限二幂片并集由内穷尽。固定两端间距的上界与给定的共同组无关。非负乘积测试用可数生成族和单调类即可读作条件测度比较。

在包住全部矩形的立方上逐轴用相互重叠的区间剪开，每个块宽 $O(1/n)$，每次两个差区域有正距。投到每个小立方时，保留所有矩形在这个立方内的部分。非空小立方只有 $O(n^2)$ 个，每个内的片数仍有统一上界。故任一方向的奇异质量至多 $C n^{2-2\nu}$，即为零。至此可以把每份有限联合律写在同一固定端 $Q$ 上。

## 3　投影的强短距极限

[体重叠 (5)–(7)](entropy.md)给出第一行 (1)、$e^{-as}I_s^\mathcal A$ 的二次上盖，以及有界柱测试的配对收敛。下面说明为何没有逃到越来越细的面资料里的剩余范数。

固定 $x\in D$ 距所读面有正距。在 $x$ 附近取一个小壳，读有界代表 $Z_s$ 实现 $e^{-as}\Theta_s(x)$ 对该壳外资料的配对，$Z_*$ 为对应 $O_Y(x)$ 的代表。可取共同有限上确界，因首能级的 $w(u)=O(u^a)$ 给固定比例小壳的二次上盖，再用一层固定缓冲的相对混合。对 $Q$ 使用固定球面本征态的有界版本。记 $\mathcal A$ 用的是任一固定有限组面。要证
$$
     \sqrt{p_s^\mathcal A}\, E_s[Z_s\mid\mathcal A]
                    \longrightarrow E_Q[Z_*\mid\mathcal A]
                       \quad\text{于 }L^2(Q).                      \tag{3}
$$

在小壳与 $\mathcal A$ 之间放一张固定立方壁，和两端都有固定正距。在壁上加独立高斯噪声，先取大但固定的报告强度，再取足够细、固定有限个方片总和，记所得向量为 $T$，白噪声协方差取单位阵。可使
$$
 \sup_{|G|\le1,\ G\in\mathcal A}
      |E_s[Z_s G]-E_s[E_s(Z_s\mid T)G]|\le\epsilon                 \tag{4}
$$
对所有充分负的 $s$ 和 $Q$ 同时成立。

说明一致性。t13s [锐面报告 (2)、(6)](../../20261211-tangent-uniqueness/fk/sharp.md)在完整微观壁报告下对任意有界内外端有 $C/\sqrt{\log(2+t)}$ 的平均条件协方差上盖。t13s 固定面报告 (2) 在固定 $t$ 下对任一有界、离面有指定缓冲的内端和外端均可一致压成有限表，两个条件均值的乘积差由 Cauchy 控制。因而先在原格取得所需两端算子界，再对两端取有界连续体柱读数传极限。有限表加非退化噪声时，分子、分母由普通有限维高斯核积分给出，条件乘积均值可传极限。各 $P_s$ 在上述固定几何上的磁单位相对原格轴距单位有统一正上下界；选择固定的实际报告增益，在原格对应紧增益区间。也可在任一趋于负无穷的列先取增益收敛子列，用比极限小一半的固定原格强度，令有限表的实际增益沿列趋同一个非零极限。下文高斯核论证同样适用这种收敛增益。最后分别在每一份律中按均方逼近两端有界读数，误差界不依赖读数。由薄层逼近可纳入远面资料。这样证明 (4)，未将 $Z_s$ 假定为统一的光滑柱函数。

置 $k_s(y)=E_s[Z_s\mid T=y]$。按短距极限 (1) 以及[体重叠 (7)](entropy.md)中的薄层步骤，$k_s(y)\to k_*(y)$ 逐点成立。确实分子是 $Z_s$ 与内壁有限迹窗向量上一个高斯核的配对，分母为严格正的同一核均值。指示方片由平面二点上盖作均方逼近。上述收敛在 $y$ 紧集一致，因为高斯及其梯度有界，分母极限有正下界，且所有 $k_s$ 有共同上盖。因此 $k_s(T)$ 可在二次范数下换为 $k_*(T)$，由紧性去尾。把独立噪声积分掉后得到内壁某个固定有界函数 $F$，若用收敛增益则先按同一紧集逼近。

由第 2 节及有限组面的 Hellinger 收敛，$(\mathcal A,\text{内壁})$ 的联合律在全变差下趋于 $Q$ 的相应联合律。故
$$
            \sqrt{p_s^\mathcal A}\, E_s[F\mid\mathcal A]
                       \longrightarrow E_Q[F\mid\mathcal A]
                    \quad\text{于 }L^2(Q).
$$
例如联合有号边际的密度收敛给 $p_s^\mathcal A E_s[F\mid\mathcal A]$ 的一次收敛，减去 $(p_s^\mathcal A-1)E_s[F\mid\mathcal A]$ 后用有界性转二次，再乘回平方根。同理 (4) 的一次误差由有界性变成至多 $C_x\sqrt\epsilon$ 的二次误差。令 $\epsilon\downarrow0$ 得 (3)。若在上述证明选取增益收敛子列，对任意列皆可如此，故结论仍为全极限。

在离面固定正距的区域，(3) 可按 $x$ 作二次空间积分，使用共同二次上盖及可数柱测试确定的可测版本。距面 $u$ 至 $2u$ 的二幂带，按体重叠 (5) 后的代表乘积估计，在积分后、投影前就有共同二次范数上盖
$$
       C_b\left[u^{4-2d}+u\int_{u/4}^4 v^{2-2d}\,dv\right]^{1/2}.
$$
$d<2$ 使尾可和，故 $e^{-as}I_s^\mathcal A$ 在平方根密度表示下强收敛到 $I_Q^\mathcal A$。对 $\mathcal C$ 得到的强收敛可将平方根乘子改成 $\sqrt{p_s^{\mathcal G_b}}$。先把极限读数用有界函数近似，两份密度都在 Hellinger 距离下趋于一；余下二次误差以边际积分，与用 $\sqrt{p_s^\mathcal C}$ 时完全相同。相减即 (1)。

## 4　精确的递推常数

将每轴 $mn$ 等分看成先 $m$ 再 $n$。给定第一层的全部胞壁，各胞内部条件独立。对内部一点，先取留在所属子胞内的小壳，再投影到全部资料，只需该胞资料。由 $Q$ 的尺度律，积分乘子为 $m^{-a}$。从第一层向第二层增加的各胞创新（新预测减旧预测）在条件下中心化，相互正交，又与第一层正交。积分时先避开所有面再去截断，按第 3 节同一薄层估计合法。因此
$$
          c_{mn}=c_m+m^{3-2a}c_n
                        =c_n+n^{3-2a}c_m .                         \tag{5}
$$
若 $d>3/2$，因 $3-2a=2d-3$，立得 (2) 第一行，常数严格正由[体重叠 (11) 之后](entropy.md)的平行面试验给 $\|I_Q^{\mathcal G_b}\|_2^2\gtrsim b^{2d-3}$，而 $I_Q^\mathcal C$ 固定。

在 $d=3/2$ 直接计算 $\|I_Q^{\mathcal G_b}\|_2^2$。不同胞内的两点给定壁后独立，故两投影的协方差精确为 $\|Y\|^2 |x-y|^{-3}$。同胞部分的积分贡献恰为 $b^3 b^{-2a}\|I_Q^\mathcal C\|_2^2$，抵消旧壁项。异胞积分在相邻胞也有限，因为位移 $h$ 小时跨分隔的体积至多 $C b |h|$。于是
$$
   c_b=\|Y\|^2\int_{D^2}\mathbf1_{\text{异胞}}|x-y|^{-3}\,dx\,dy .
$$
先只计 $|x-y|>\epsilon$。记 $F(\epsilon)$ 为去掉异胞要求的同一积分，不带 $\|Y\|^2$。同胞部分按换元为 $F(b\epsilon)$。由 $|D\cap(D+h)|=1+O(|h|)$，
$F(\epsilon)-F(b\epsilon)\to4\pi\log b$。证得 (2) 第二行。没有选择接触项的约定。

## 5　条件 Hellinger 上盖及可观测的一次漂移

换参数 $\lambda=e^{as}/a$，令 $\lambda=0$ 对应 $Q$。下文在本节中以 $\lambda$ 作下标，$p_\lambda=p_s^{\mathcal G_b}$，$p_\lambda^0=p_s^\mathcal C$，$U_\lambda=U_{s,b}$。$K_\lambda$ 表给定胞壁后新资料的概率核。则
$$
      E_\lambda\operatorname{Hell}^2(K_\lambda,K_0)
           +E_Q\operatorname{Hell}^2(K_\lambda,K_0)=O_b(\lambda^2).
                                                                    \tag{6}
$$
更重要的是，对有界读数 $\phi$，假设 $E_Q(\phi\mid\mathcal C)=0$，则
$$
 \boxed{\quad
   E_\lambda(\phi\mid\mathcal C)
       =\lambda B_\phi+o_{L^1(Q)}(\lambda),\qquad
             B_\phi=E_Q(\phi U_b\mid\mathcal C) .\quad}             \tag{7}
$$
若左端改在 $P_\lambda$ 边缘下估计，可将 $B_\phi$ 先截到 $[-M,M]$，误差除以 $\lambda$ 后的上极限至多 $E_Q|B_\phi-[B_\phi]_M|$。

给出 (6) 的细节。关于 $\lambda$ 的联合得分为 $S_\lambda^0+U_\lambda$，第一项是壁得分。由第 3 节近区估计及真面稿 (6) 的远区估计，联合得分可以写成 $N_\lambda+F_\lambda$，其中
$$
        \|N_\lambda\|_{L^2(P_\lambda)}\le C_b,\qquad
        F_\lambda\in\mathcal C,\quad
        \|F_\lambda\|_\infty\le C_b\lambda^{\nu/a-1} .
$$
近区取距 $D$ 有界的整个大球，有限组面带估计适用；远区点代表完全在胞外，故只读胞壁。$Q$ 与各联合律等价，允许在同一底空间取这些上界。区间积分式按[有限表引理](../../20261211-conformal-locality/escape/trace/equivalence.md)用于固定有界 Borel 测试，给密度的 $L^1$ 绝对连续路径。具体用 $1+\int_0^\lambda p_u(N_u+F_u)\,du$ 表示版本。由得分二次范数在零端可积，平方根密度 $f_\lambda$ 在 $L^2(Q)$ 绝对连续且 $f'_\lambda=f_\lambda(N_\lambda+F_\lambda)/2$，先对 $\sqrt{p+\epsilon}$ 作链式法则再由支配收敛即可。各核及得分的联合可测版本可由可数生成分割取得。

令 $D_\lambda=f_\lambda-E_Q(f_\lambda\mid\mathcal C)$。对导数作相同投影，远区项恰为 $F_\lambda D_\lambda/2$。由 $D_0=0$ 和 Gronwall 得 $\|D_\lambda\|_2\le C_b\lambda$。此平方范数为给定壁亲和度 $\mathcal A_\lambda$ 的 $E_\lambda(1-\mathcal A_\lambda^2)$，而条件 Hellinger 平方为 $2(1-\mathcal A_\lambda)$。控制 $Q$ 下的期望时，令 $g_\lambda=\sqrt{p_\lambda^0}$，壁得分也能用相同 $F_\lambda$ 和 $E_\lambda(N_\lambda\mid\mathcal C)$ 分解。故
$$
      g_\lambda=\exp\!\left(\tfrac12\int_0^\lambda F_u\,du\right)
                             +O_{L^2(Q)}(\lambda)
$$
由线性方程直接得出。首项一致趋一，故 $\{g_\lambda<1/2\}$ 的 $Q$ 质量为 $O(\lambda^2)$；其余处用 $P_\lambda$ 的界。证得 (6)。

写 $m_\lambda=E_\lambda(\phi\mid\mathcal C)$。由 (6)，在 $Q,P_\lambda$ 下 $\|m_\lambda\|_2\le C_\phi\lambda$。密度求导并投到壁上得
$$
    \partial_\lambda(p_\lambda^0 m_\lambda)
      =E_Q[p_\lambda\phi U_\lambda\mid\mathcal C]
                            +p_\lambda^0 m_\lambda S_\lambda^0 .
$$
第一项在 $L^1(Q)$ 趋于 $B_\phi$，由 (1) 及 $f_\lambda\to1$。第二项的一次范数为 $O(\lambda^{\nu/a})$，用壁得分二次上盖即得。积分并用
$E_Q |(p_\lambda^0-1)m_\lambda|\le\|g_\lambda-1\|_2\|(g_\lambda+1)m_\lambda\|_2=o(\lambda)$ 得 (7)。截断版用 $p_\lambda^0 m_\lambda$ 的展开和 $p_\lambda^0\to1$ 于一次范数即得。
