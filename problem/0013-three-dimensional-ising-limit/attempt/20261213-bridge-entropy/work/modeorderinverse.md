# 局部有效作用尺度导数的本质谱和临界可和阶

## 1　真空方差单位下的结论

用[遍历稿](modeorderminimal.md)的 $M,\mu,d,e,X_t$ 及候选输入，另用[临界有效作用](criticalfredholm.md)、[体谱 (3)–(5)](bulkspectrum.md)。给定任一 $\varepsilon>0$，取遍历稿第 3 节同一枚任意弱正源 $h$，在其支撑之外取有界开集 $\Omega$，包含当中的全部小立方且闭包仍离源正距。若 $M$ 最小，则源适用整个支撑。以下为纸面候选。

把 $C_c^\infty(\Omega)$ 按基点真空方差完备化为 $H_\Omega$。在求导时固定此 Hilbert 度量，记 $J$ 为它的 Riesz 映射。改变的是场律，外端背景 $h$ 也保持固定。取只让 $\Omega$ 内源 $v$ 变化的压力及其局部 Legendre 对偶，
$$
      P_t^\Omega(v)=P_{X_t}(h+v)-P_{X_t}(h),\qquad
      m_t=DP_t^\Omega(0),\qquad
      \Gamma_t^\Omega=(P_t^\Omega)^* .
$$
令
$$
     C_t=J^{-1}D^2P_t^\Omega(0),\qquad
     L_t=D^2\Gamma_t^\Omega(m_t)J=C_t^{-1}.
$$
这是先限制源空间再反演的实际二阶有效作用，沿各自背景对应的磁化求导。记 $W_X=\widehat G_X$，$W_X(k)$ 也按径向变量 $k>0$ 书写。定义
$$
            R(X)=(2d-3)-\left.k\partial_k\log W_X(k)\right|_{k=1}.
$$

**若真空二点在支撑上不全是 $r^{-2d}$，** 则对 $\mu$ 几乎所有基点，
$$
     \boxed{\quad
       \operatorname{spec}_{\rm ess}(\dot L_0)
          =[-\max_M R,-\min_M R],\qquad
                \min_M R<0<\max_M R .\quad}                         \tag{1}
$$
本条适用于任意非空此类 $\Omega$，甚至 $h=0$。若 $M$ 最小，则每个基点适用。用另一磁幂 $d'$ 时本质谱只平移 $-2(d'-d)$。故当这段区间有宽度时，没有一个磁单位能把导数变成紧算子。

**若真空二点在整个支撑上都是 $r^{-2d}$，** 采用上面选定的 $h,\Omega$。则 $\dot L_0$ 紧，在测度大于 $1-\varepsilon$ 的基点集上，两列正、负特征值的模分别满足
$$
    \boxed{\quad
      \lambda_n^\pm(\dot L_0)=n^{-e/3+o(1)},\qquad
      \sum_n\lambda_n^\pm(\dot L_0)^q<\infty
                     \quad\Longleftrightarrow\quad q>3/e .\quad}     \tag{2}
$$
这里 $q>0$，临界等号**两列都发散**。若 $M$ 最小，则每个基点有更直接的不等式
$$
                \lambda_n^\pm(\dot L_0)\asymp 1/p_X(n^{-1/3}),
                          \qquad p_X=\sqrt{K_X}.                     \tag{3}
$$
(3) 不对非典型点推断平均指数。特别在真正周期上，(2) 的 $o(1)$ 可去掉并换成双边常数。

## 2　固定基点上的算子微分

$G_{X_t}$ 的 Fourier 密度为 $e^{(2d-3)t} W_X(e^{-t}k)$。由[临界反演](criticalfredholm.md)的谱比较，$W_X(k)\asymp |k|^{-3} G_X(1/|k|)$，固定有限阶 Euler 导数有同一上盖。后句可将 $G_X$ 在空间二幂环上分片，按[热荷稿第 3 节](thermalmetric.md)同法使用磁差分。由此在小时间段上真空范数双向可比，真空协方差在固定度量下按算子范数可微。$R$ 也在基点连续，因各远近片一致可截断。由临界反演的实源 Hessian 双边界，$C_t$ 有一致正下盖和上盖，限制到闭子空间不改变。解析逆函数定理给局部反演。

写 $D_t=G_{X_t}-D^2P_{X_t}(h)$，取光滑紧支截断 $\chi$ 在 $\overline\Omega$ 上为一且离源正距。下证在 $H_\Omega$ 上 $J^{-1}D_0$ 与 $J^{-1}\dot D_0$ 都是紧算子，并有
$$
          s_n(J^{-1}\dot D_0)\lesssim 1/p_X(n^{-1/3}).              \tag{4}
$$
同时 $t$ 的两阶差分受一致算子范数控制。以此得
$$
        \dot L_0=-C_0^{-1}\dot C_0 C_0^{-1},
             \qquad \dot L_0+J^{-1}\dot G_{X_0}\quad\text{紧}.        \tag{5}
$$
这里的 $C_0$ 为基点的有场协方差。

为证 (4)，先在全体积源 Hilbert 空间上作 $\chi D_t\chi$，压力窗不截。由[恢复稿 (4)–(5)](modeorder.md)，把 $D_t$ 或其前两阶时间导数乘两枚 $\chi$ 后记作核 $A$。任意阶共同平移导数也有该稿上盖，因为共同平移可直接转给光滑背景源及 $\chi$。需第二阶时间导数时在同一高阶插值中多取一阶即可。在 Fourier 表示，置 $\langle p\rangle=1+|p|$，则
$$
     |\partial_{p,q}^j\widehat A(p,q)|
       \le C_{j,N}\langle p-q\rangle^{-N}
                       \langle p\rangle^{-3}a_X(1/\langle p\rangle).
                                                                    \tag{6}
$$
这是[体谱 (4)](bulkspectrum.md)的共同平移分部及对角分片。频率微分只多乘固定支撑上的多项式，故不影响上盖。

以真空方差为度量即看 Fourier 核 $\widehat A(p,q)/\sqrt{W_X(p)W_X(q)}$。将 $p,q$ 分成单位立方，以 $i,j\in\mathbb Z^3$ 编号。其每个小块的迹范数上盖是
$$
           C_N\langle i-j\rangle^{-N}/p_X(1/\langle i\rangle).
$$
确实先对未除 $W$ 的核，用略大立方光滑截断并展双 Fourier 级数。(6) 给绝对可和的秩一系数总和，左右再乘各自立方上 $W^{-1/2}$ 的上确界。由谱比较、滑动幂和 $a_X\asymp G_X/p_X$ 得所称上盖，$\langle i-j\rangle$ 的固定幂损失可吸收。此法不需在原点微分 $W^{-1/2}$。

在 $|i|\le L$ 的输出端求和，迹范数至多 $C L^3/p_X(1/L)$，因热上指数小于三。余下的块按 Schur 估计算子范数至多 $C/p_X(1/L)$。前者用第 $n$ 奇异值不超过迹范数除以 $n$，取 $L=n^{1/3}$ 得 (4)。限制到 $H_\Omega$ 是正交压缩。二阶时间导数上盖也给标量 Taylor 余项一致界，因此 (5) 是范数导数。

## 3　一个真空谱区间

在全体积源空间中 $J^{-1}\dot G_{X_0}$ 对应乘子
$$
          r_X(k)=(2d-3)-k\partial_k\log W_X(k)
                           =R(S_{-\log k} X),\qquad k>0 .
$$
限制到 $H_\Omega$ 是其压缩。本质谱恰为 $r_X$ 在无穷远的全部聚值，亦即闭区间
$[\liminf_{k\to\infty}r_X(k),\limsup_{k\to\infty}r_X(k)]$。理由如下。

* 任何有限频球截断在压缩后紧。对于 $f\in H_\Omega$，$\widehat f(k)$ 在紧频球上以 $C\|f\|_{H_\Omega}$ 控制，用 $f$ 对 $\chi e^{ik\cdot x}$ 配对以及 $W^{-1}$ 的多项式上盖即可。故 $f\mapsto 1_{|k|\le L}\sqrt W\widehat f$ 为 Hilbert–Schmidt，按正交基对有界点评价求平方和后用 $W$ 局部可积。高频部分的二次型落在相应上下界内。
* 对任何聚值取 $k_j\to\infty$，用 $\Omega$ 内同一非零光滑紧支窗 $\phi$ 乘 $e^{ik_j x_1}$，按真空范数归一。其 Fourier 二次质量平移后紧，范数平方与 $W_X(k_j)$ 可比，由谱比较和窗的快速衰减。原点固定小球用 $W$ 局部可积单独处理。因此序列弱趋零，且 $r_X$ 在平移后的任一固定紧球上与 $r_X(k_j)$ 差趋零，由一阶 Euler 界。于是得压缩前、后的同一 Weyl 序列。

遍历典型点的负半轨道反复访问支撑中每个相对开集，最小集上每点都成立。结合 (5) 得 (1) 的区间。还需判断符号。用[遍历稿第 2 节](modeorderminimal.md)的乘子 $m_t=e^{dt}g_X(e^t)$，
$$
     \int_0^T R(S_t X)\,dt
          =2\log m_T(X)+\log W_{S_T X}(1)-\log W_X(1).
$$
按不变概率积分得 $\int R\,d\mu=0$。若 $R$ 在支撑恒零，则沿整条轨道 $r_X(k)=0$，故 $W_X(k)$ 为纯幂。原点无原子，二点在远端衰减，换回位置并按 $G_X(1)=1$ 给出 $G_X(r)=r^{-2d}$。因此在第一种情形有严格两号。

## 4　热项在两侧都达到临界阶数

第二种情形 $\dot G_{X_0}=0$。在 $\Omega$ 各内小立方中用[遍历稿第 4 节](modeorderminimal.md)的两组正负网格空间，选到 $\dot j_X(b)=0$ 时每组维数至少 $c b^{-3}$，相应 $\pm\dot D_0$ 以体积二次范数计有下盖 $c b^3 a_X(b)$。同一网格上真空范数平方至多是体积二次范数平方乘 $C b^3 G_X(b)$，由[体谱第 3 节](bulkspectrum.md)的消矩行和。故两列在 $n\le c b^{-3}$ 时均有下盖 $c/p_X(b)$。从 $J^{-1}\dot D_0$ 到 $\dot L_0$ 用 (5) 中有界可逆的合同变换，保留两号和比较常数。结合 (4) 与遍历稿中选 $b$ 的结论，得到 (3) 及 (2) 的对数阶，剩下临界等号。

给出一维回归的短证，不要求时间一步遍历。令 $T=S_{-1}$，$f(X)=\log l_{-1}(X)$，其中 $l_t=e^{et}p_X(e^t)$。则 $f_n=\sum_{j=0}^{n-1}f(T^j X)=\log l_{-n}(X)=o(n)$ 几乎处处。变换
$$
            (X,v)\longmapsto (TX,v+f(X))
$$
保存 $\mu\times dv$，没有正测游荡集。否则取其中一块有限条带内的正测子集 $E$，测度 $a>0$。任取 $\eta<a/8$，还可取测度大于 $a/2$ 的子集使 $|f_n|\le\eta n$ 对充分大 $n$ 一致。其前 $n$ 个互离像都在长度 $2\eta n+O(1)$ 的条带，矛盾。因此每个可测集内几乎每点无穷次返回，因不再返回者构成游荡集，再按最后返回次数分组即可。

作用于可数拓扑基中的 $U\times[0,1]$，由 Fubini，对几乎每个 $X$ 及每个含它的基邻域 $U$ 有无穷多个 $n$ 使
$$
            T^n X\in U,\qquad |\log l_{-n}(X)|\le1 .
$$
若[遍历稿](modeorderminimal.md)的 $J(X)=\dot j_X(1)$ 不恒零，在该典型基点的负半轨道中选使 $J$ 各取一号的两个固定时间，缩小 $U$ 使这两号对 $U$ 内基点仍成立。因此上述每次返回后，只再走有界时间便能取到 $\dot j_X(b)=0$，且 $b\asymp_X e^{-n}$。若 $J$ 恒零，直接取 $b=e^{-n}$。于是这些尺度有 $p_X(b)\asymp_X b^{-e}$。取 $N_b=\lfloor c b^{-3}\rfloor$，便有
$$
        \sum_{N_b/2\le i\le N_b}\lambda_i^\pm(\dot L_0)^{3/e}
            \gtrsim_X N_b\, b^3\gtrsim_X1.
$$
抽取互离区间即可。证明了两列临界发散。

结论区分了两种可能的实际运动。若能证明所有此类局部 Legendre Hessian 的尺度导数为紧且属 Hilbert–Schmidt，则第一种运动会被排除，第二种必须满足 $e>3/2$。若能证到 $3/2$ 阶 Schatten 类，由 $e<2$ 便可排除两种运动。已有实源解析性和紧性只控制在固定真空上换源，尚未给出跨真空的这份界。
