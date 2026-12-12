# 一枚原子的楔生成场

本端 ising-c4-07，Lacia。采用[最高项 (1)–(4)](highest.md)的单切线候选条件。只在纯有限原子标准表示 $(\mathcal H_{\rm fin},\mathcal N_{\rm fin},\Omega)$ 内工作，以下简写为 $\mathcal H,\mathcal N,\Omega$。假设 $\mathcal H_1\ne0$。此层上每份概率恰为一枚原子；因质心零，内部位置必为零。反之在 $b>0$ 上，若 $\kappa=0$，则也在此层。

## 生成与消灭

记 $S_0$ 为 $\mathcal N$ 的闭 Tomita 算子，$\mathcal K_1=\{\xi\in\mathcal H_1:S_0\xi=\xi\}$。$P_1$ 与 $S_0$ 交换，因为总计数与模群及模共轭都交换。$\mathcal K_1$ 是标准实子空间。用 $N$ 表总计数，$\mathcal H_n=P_n\mathcal H$。对 $\xi\in\mathcal K_1$ 置
$$
     a^*(\xi)|_{\mathcal H_n}=C_{1n}(\xi\otimes\,\cdot\,),\qquad
     a(\xi)|_{\mathcal H_{n+1}}
                     =\big(a^*(\xi)|_{\mathcal H_n}\big)^*,
                      \qquad a(\xi)\Omega=0 .
$$
在有限计数代数直和上取 $T_\xi=a^*(\xi)+a(\xi)$。则
$$
   \boxed{\quad
       T_\xi\text{ 本质自伴，闭包从属于 }\mathcal N,
          \qquad T_\xi\Omega=\xi .
       \quad}                                                       \tag{1}
$$
以下同一符号也指闭包。对任意 $B\in\mathcal N'$，$B\Omega\in\operatorname{Dom}T_\xi$ 且 $T_\xi B\Omega=B\xi$。不要求 $B\Omega$ 有有限计数期望。

## 域及从属性

由[最高项的范数](highest.md#结论)，有限计数域上有
$$
          \|T_\xi w\|\le 2\|\xi\|\|(N+1)^{1/2}w\| .
$$
次数至多 $n$ 的向量作用 $k$ 次至多付 $(2\|\xi\|)^k\sqrt{(n+k)!/n!}$，因此有限计数域由整解析向量组成。对称性及解析向量判据给本质自伴性，且 $\operatorname{Dom}\sqrt{N+1}$ 在闭包域中。也可直接验亏格为零。若 $T_\xi^* z=\pm iz$，以 $P_{\le n}z$ 测试取虚部，得
$$
     \|P_{\le n}z\|^2\le
        \|\xi\|\sqrt{n+1}\,\|P_n z\|\,\|P_{n+1}z\|.
$$
若 $z\ne0$，则右端两范数之积至少为 $c/\sqrt{n+1}$ 于大 $n$，与其可和性矛盾。

先取 $\xi=P_1 A\Omega$，$A=A^*\in\mathcal N$。按[计数系数 (1)](degree.md)及[最低项 (4)](highest.md#最低项由最高项给出)，
$$
      F_{1m}(A,B)
              = a^*(\xi)P_m B\Omega+a(\xi)P_m B\Omega .
$$
$m=0$ 时只取第一项。因而在实 $t$ 的原点邻域
$$
               T_\xi t^N B\Omega=\Phi_t'(B)\xi .                     \tag{2}
$$
左端的向量级数在 $|t|<1$ 收敛，右端在每个实 $|t|<1$ 的邻域都有解析延拓。核验后一点时只需对 $s$ 的一次系数采用[计数稿的双展开](degree.md#共同全纯与系数的稳定性)。把第二个实区间换成以该 $t$ 为中心、半径足够小的线段，使变形椭圆留在单位盘；第一段仍在原点，故同样有局部双解析性。实解析唯一性给 (2) 于 $0<t<1$。令 $t\uparrow1$，$t^N B\Omega\to B\Omega$，$\Phi_t'(B)\to B$ 强成立，因在真空上收敛、范数一致有界且 $\mathcal N\Omega$ 稠密。由 $T_\xi$ 闭性即得所需公式。

对任意 $\xi\in\mathcal K_1$，取 $A_j=A_j^*$ 使 $P_1 A_j\Omega\to\xi$。这由 Tomita 核 $\mathcal N\Omega$ 上的逼近及取 Hermitian 部分得到。$T_{P_1A_j\Omega}$ 在有限计数向量上收敛到 $T_\xi$。将 $T_{P_1 A_j\Omega}B\Omega=B P_1 A_j\Omega$ 对这些向量测试取极限，由本质自伴性得 $T_\xi B\Omega=B\xi$。

最后 $\mathcal N'\Omega$ 是 $T_\xi$ 的算子核。事实上它在线性空间 $\operatorname{Dom}\sqrt{N+1}$ 的图范数中稠密于每个固定有限层。可对 $t^N B\Omega=\Phi_t'(B)\Omega$ 在 $t=0$ 取有限差商逼近各系数，因该级数在 $|t|<1$ 对此图范数也绝对收敛。各层内 $P_m B\Omega$ 稠密，故普通有限计数向量全可按 $T_\xi$ 图逼近。对每个对楔酉 $U$，已证的 $T_\xi B\Omega=B\xi$ 用于 $UB$ 即得 $UT_\xi=T_\xi U$ 在此核上成立，再用 $U^*$ 和闭性得强对易。$C_{10}$ 以真空作单位，所以 $T_\xi\Omega=\xi$，证 (1)。

## 仅用光向能量的估计

若 $\xi\in\operatorname{Dom}b^{-1/2}$，则有
$$
 \boxed{\begin{aligned}
    \|a^*(\xi)w\|^2
      &\le\|\xi\|^2\|w\|^2+
                            \|b^{-1/2}\xi\|^2\|\sqrt b\,w\|^2,\\
    \|a(\xi)w\|^2&\le\|b^{-1/2}\xi\|^2\|\sqrt b\,w\|^2 .
 \end{aligned}}                                                      \tag{3}
$$
先取固定计数的输入。对[最高稿第二节](highest.md#各分割上的等距映射)中有限分割的算子，第一枚原子可落在输出各格 $D$ 中之一，输出在每个活跃格都恰有一枚原子。按输出格集合分块，令 $u_D$ 是把该格作为新原子的输出项。该格动量为 $l_D>0$，总动量 $b=\sum_D l_D$。在联合谱上 Cauchy 给
$$
                  \left\|\sum_D u_D\right\|^2
                   \le\sum_D\langle u_D,b\,l_D^{-1}u_D\rangle .
$$
这里范数指相应输出分量在 Hilbert 空间中的范数。由等距映射交织，$b\,l_D^{-1}$ 对应输入两端的 $1+b_1^{-1} b_2$。求和得到第一式，因为分割只保留了部分互不相撞的输入投影。对第二式，与任一低一层的单位向量 $z$ 配对，写
$$
    |\langle C_{1n}^{\mathcal P}(\xi\otimes z),w\rangle|
       \le\left(\sum_D\|l_D^{-1/2}u_D\|^2\right)^{1/2}
                \left(\sum_D\|l_D^{1/2}w_D\|^2\right)^{1/2}.
$$
两和式均还包括输出格集合求和，$w_D$ 是该集合中的 $w$ 分量，每个活跃格各用一次。第一因子至多 $\|b^{-1/2}\xi\|$，第二因子至多 $\|\sqrt b\,w\|$。按分割强极限取配对即得第二式。两式按计数层相加，再以有限计数谱截断和闭性得到 (3) 于 $\operatorname{Dom}\sqrt b$。特别该域在 $T_\xi$ 域中。

满足该附加图条件的 $\xi$ 在 $\mathcal K_1$ 中稠密。对任意 $\xi$ 取 $\xi_\epsilon=(1-e^{-b/\epsilon})\xi$ 虽可去掉小动量，却未必保持实子空间。可改用
$$
        \xi_\epsilon=\xi-\int_0^\infty
                          \epsilon e^{-\epsilon t} e^{itb}\xi\,dt .
$$
由正时间向内性保持 $\mathcal K_1$，在 $b$ 谱上乘 $-ib/(\epsilon-ib)$，故满足图条件且趋于 $\xi$，因为该层无真空。

## 横向支撑

若 $\xi$ 的唯一原子位于 $D$，则 $T_\xi$ 从属于固定子代数 $\mathcal N\cap\{L_{D^c}\}'$。事实上 $e^{itL_{D^c}}T_\xi e^{-itL_{D^c}}$ 在 $t\ge0$ 仍是从属自伴算子，有相同的真空向量。它在 $\mathcal N'\Omega$ 上和 $T_\xi$ 一致，因后者以该空间为核，两者自伴故相等。于是与 $L_{D^c}$ 强对易。对任一该块内的有理内函数乘积或其它固定 $\xi$ 的向内酉同理。

**限制。** 这是在纯有限原子标准楔上的构造。未证明 (3) 自动提升至整个原 Hilbert 空间，也未证明 $T_\xi$ 能局域到有界菱形。若一枚原子层不存在，以上不能直接产生两枚原子层上的同类生成场。
