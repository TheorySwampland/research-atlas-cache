# 任意位置和动量标签的计数 Leibniz 界

以[原子动量的 Schur 乘子 (2)](schur.md#紧谱窗) 为候选输入。记 $\mathfrak X=\mathbb R\times(0,\infty)$，每个共同谱点上取计数测度
$$
                       m=\sum_{y:l_y>0}\delta_{(y,l_y)}.
$$
位置不同的原子即使光向动量相同也分别计数。对可测非负权 $f$ 记 $m(f)=\int f\,dm$ 及 $m_\xi(f)=\langle\xi,m(f)\xi\rangle$，后一式按非负型读，允许无穷。用 $m(E)$ 表 $m(\mathbf1_E)$。下文不要求非真空的有限计数扇区存在。

## 计数测度的逐集上界

对任意 $A\in\mathcal N,\ B\in\mathcal N'$，任意非负 Borel 权 $f$，有
$$
 \boxed{\displaystyle
       \sqrt{m_{AB\Omega}(f)}
           \le\|A\|\sqrt{m_{B\Omega}(f)}
                    +\|B\|\sqrt{m_{A\Omega}(f)} .}                 \tag{1}
$$
零算子情况直接取零。特别一端向量和另一端向量都不占的任意给定位置、动量联合事件，在乘积向量上也没有原子。允许先在右侧更换各自所在楔中保持范数且与 $m$ 交换的共轭，例如向相反方向分离的光线平移。

先取 $f(y,l)=\mathbf1_I(y)\varphi(l)$ 或有限多个此类非负权之和，$\varphi\in C_c^\infty(0,\infty)$。有 $m(f)=S,\ F=S-iG$，采用[Schur 乘子 (1)](schur.md)的记号。$|F|\le C_f b$。设 $A,B$ 对 $b$ 的平移光滑，如此 $A\Omega,B\Omega,AB\Omega$ 均在 $\operatorname{Dom}b$。对 $V_t=e^{-tF}$ 使用 [chart/weight (3)](../chart/weight.md#小原子总量的一致界)，并用
$$
                 t^{-1}(1-\Re V_t)\longrightarrow S
                     \quad\text{强于 }\operatorname{Dom}b .
$$
确实逐谱点成立且绝对值受 $|F|$ 控制。即得 (1)。

对上述三个光滑向量，任一正紧动量段上的 $m_\xi$ 均有限，因 $\int l\,dm\le b$。取任意 $r>0$，平方后由 Cauchy 得测度上盖
$$
          m_{AB\Omega}\le
               (1+r)\|A\|^2m_{B\Omega}
                     +(1+r^{-1})\|B\|^2m_{A\Omega}.                \tag{2}
$$
先在位置集乘光滑动量窗上已得，故在相应的有限段上由矩形生成和测度唯一性成立。具体对每个位置集先由动量上的正测试得到不等式，再用有限不交矩形并生成的代数及单调类。正紧段穷尽动量轴。对任意 $f$ 积分后优化 $r$ 得 (1)。

最后以趋于单位的正时间光滑紧支概率核对 $A$ 作 $b$ 平移平均，负时间对 $B$ 同样作。两侧留在各自楔代数，范数不增，且真空向量仅多出与 $m$ 交换、绝对值至多一的动量乘子。因此右侧不增，左侧用乘积的强收敛和非负闭型的下半连续性，得原断言。

## 一个标量密度版本

若 $A\Omega,B\Omega$ 的 $b$ 期望有限，则 $m_{A\Omega},m_{B\Omega},m_{AB\Omega}$ 都对 $dy\,dl$ 绝对连续。对每个向量，逐内部谱点给定质心零的位置 $x_i$ 和质量 $w_i>0$ 后，绝对位置和光向动量是
$$
                       (Y,b)\longmapsto(Y+x_i,bw_i).
$$
按[位置表示](../chart/odd.md) 的 $dY\,db/b$ 积分，每个固定标记的像绝对连续，求可数和即可。局部有限性如上及 (2)。写 $j_\xi(y,l)$ 为这些密度，则几乎处处
$$
             \sqrt{j_{AB\Omega}}
                 \le\|A\|\sqrt{j_{B\Omega}}
                            +\|B\|\sqrt{j_{A\Omega}} .
$$
用 (2) 对可数个正有理 $r$ 取共同满测集后优化。右侧原有的单变量动量代价现在可限制到任意联合标签，未在该结论中取真实法向能量的加权矩。

## 一阶的算子实现

先固定 $f=\mathbf1_I\varphi$ 如上，或有限非负和。存在 Hilbert 空间 $\mathcal K_f$，两份彼此对易的正规幺表示
$$
               \pi_f:\mathcal N\to B(\mathcal K_f),\qquad
               \pi'_f:\mathcal N'\to B(\mathcal K_f)
$$
及闭线性算子 $\delta_f:\operatorname{Dom}\sqrt S\to\mathcal K_f$，使
$$
 \boxed{\begin{aligned}
              \|\delta_f\xi\|^2 &= m_\xi(f),\\
       \delta_f(AB\Omega)&=\pi_f(A)\delta_f(B\Omega)
                                 +\pi'_f(B)\delta_f(A\Omega).
 \end{aligned}}                                                      \tag{3}
$$
第二行只要求两份输入在定义域内。还可令 $\mathcal K_f$ 是在两表示下由 $\delta_f$ 的像生成的最小空间。下面内积的右槽线性。

对[完全正实现 (2)](schur.md)按 [chart/weight](../chart/weight.md#小原子总量的一致界) 的构造，取 Stinespring 空间 $\mathcal K_t$ 和左、右表示 $\pi_t,\pi'_t$。即
$$
 \begin{gathered}
    \langle A\otimes\xi,D\otimes\eta\rangle_t
                     =\langle\xi,\Phi_t(A^*D)\eta\rangle,\\
    U_t A\Omega=A\otimes\Omega,\qquad W_t\xi=1\otimes\xi,\qquad
               W_t^* U_t=V_t .
 \end{gathered}
$$
$U_t$ 交织左表示，$W_t$ 交织右表示，$U_t\Omega=W_t\Omega$。故
$$
              \delta_t=(U_t-W_t)/\sqrt{2t}
$$
满足 (3) 第二行的逐 $t$ 等式，且 $\|\delta_t\xi\|^2=\langle\xi,(1-\Re V_t)\xi\rangle/t$。在 $\operatorname{Dom} b$ 上取 $t\downarrow0$ 的 Hilbert 空间超积，即对一致有界向量列用沿一枚自由超滤的内积极限去零空间完备化。两表示沿超积逐坐标定义，先不假定正规。$\delta_t$ 在该域上的极限 $\delta_f$ 保持 $\sqrt S$ 的内积，故可按 $\|\sqrt S\,\cdot\,\|$ 延至其整个定义域，原域为核域因为可截取 $b$ 有界带。这给闭算子，右侧零空间允许非平凡。先保留两份输入对 $b$ 平移光滑的 (3)。对一般输入作上一节的光滑逼近，在 $\sqrt S$ 图范数中收敛。乘积亦在图范数中收敛的核验放在下节末尾。

## 正规性和矩阵元

对 $C,D\in\mathcal N'$ 取 $b$ 平移光滑，$A\in\mathcal N$ 任意。有限 $t$ 上有
$$
          2t\,\delta_t^*\pi_t(A)\delta_t
                =A+\Phi_t(A)-V_t A-A V_t^* .
$$
在 $C\Omega,D\Omega$ 上作配对，用
$$
   \langle C\Omega,\Phi_t(A)D\Omega\rangle
                       =\langle D^*C\Omega,V_t A\Omega\rangle .
$$
将导数移到光滑的向量，得到
$$
 \boxed{\begin{aligned}
   2\langle\delta_f C\Omega,\pi_f(A)\delta_f D\Omega\rangle
       ={}&\langle F^* C\Omega,A D\Omega\rangle
            +\langle C\Omega,A F^*D\Omega\rangle\\
          &-\langle F^*D^*C\Omega,A\Omega\rangle .
 \end{aligned}}                                                      \tag{4}
$$
$F^*$ 的复号在这里由作用于 $\mathcal N$ 的 $V_t=e^{-tF}$ 确定。最后项的 $D^* C$ 先作用真空。由 (4)，$\pi_f$ 在所有这种向量上的泛函正规。对右侧表示同理，互换两楔和 $F,F^*$。具体在原 Stinespring 空间中 $U_t^*\pi'_t(B)U_t$ 是右楔的保真空映射，其实施算子为 $V_t^*$，由与左作用对易和 $U_t\Omega=W_t\Omega$ 得到。故有同一计算。

这些 $\delta_f C\Omega$ 在 $\delta_f$ 的像中稠密。因为 $\mathcal N'\Omega$ 稠密，先用单侧光滑紧支核卷积，按 $\sqrt S\le C_f^{1/2}\sqrt b$，光滑后的图误差由原向量误差乘有限的 Fourier 乘子界控制。对给定 $\operatorname{Dom}\sqrt S$ 中的向量，向单位近似的卷积在其图范数下收敛。左侧同样。两表示交换，故在其共同作用于像所生成的整个空间上都正规。例如 $\pi_f(A)\pi'_f(B)\delta_f\xi$ 对左侧正元网的期望由 $\|B\|^2$ 乘 $\delta_f\xi$ 对 $A^*(\,\cdot\,)A$ 的正规泛函上盖。对有限和用 Cauchy，再取闭包。

最后若 $A\Omega,B\Omega\in\operatorname{Dom}\sqrt S$，取两端光滑逼近 $A_j,B_j$。由 (3) 光滑版和正规性，其右侧因强星有界收敛而按范数收敛。左侧输入 $A_jB_j\Omega$ 强收敛，按闭性得所述一般 (3)，同时证明了乘积图收敛。全篇只得到两份分别正规且彼此交换的表示，不从中假定它们的联合表示为空间张量积。
