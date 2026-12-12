# 强面源检出二次位置损失的入口

**条件结果。** 用[逐槽修正 (1)–(4)](velocity.md)、[面压强 (2)–(4)](pressure.md)、[损失 (4)–(8)](loss.md)、[磁点任意外表导数](../../20261211-conformal-locality/local/point.md)、[反号根压强 (1)–(2)](../../20261211-conformal-locality/choice/magnetic/pressure.md)及其候选输入。固定任一实际磁切线，$g(1)=1$。记
$$
     b=\frac{|p|^2}{A^2},\qquad
     W_* (f)=V(f)-\xi(f)+\tfrac12 b\,\xi(f),\qquad
     E_{t f} Z=\frac{E[Z e^{t\xi(f)}]}{E e^{t\xi(f)}} .
$$
$A$ 是物理法向生成元，$|p|$ 是水平动量的模，$W_*$ 为[损失稿 (8)](loss.md)中的 $U$，窗可变。对 $t>0$ 记 $a_X(t)=\log E e^{t\xi({\bf1}_{(0,1)^2})}$。下文的严格性在尺度切线也成立。

## 谱乘子一项有界

任一实 Schwartz 窗 $f$ 有
$$
   \boxed{\quad b\,\xi(f)=\int_0^\infty s\,P_s\xi(-\Delta f)\,ds,
    \qquad \|b\,\xi(f)\|_\infty\le C(\|f\|_1+\|\Delta f\|_1).\quad}    \tag{1}
$$
积分按二次空间，$\Delta$ 为通常二维 Laplace 算子。对 $s\le1$，由磁点上盖，$\|P_s\xi(-\Delta f)\|_\infty\le C g(s)\|\Delta f\|_1$。对 $s>1$，把两次空间导数移到磁点，用正高度 $s$ 的磁点与任何可积面读数的分离配对，得 $C s^{-2}g(s)\|f\|_1$。两端乘 $s$ 可积。谱恒等式见损失稿 (9) 之后。没有将 $A^{-2}$ 本身看作有界乘子。

## 入口的非线性与大强度符号

对任意**非零**实 Schwartz 窗 $f$，不要求同号，有仅依赖 $f$ 和上游常数的 $\epsilon>0,T<\infty$，使
$$
 \boxed{\begin{aligned}
       -C_f &\le \frac{t}{a_X(t)} E_{tf} W_*(f)\le-\epsilon
                                                     &&(t\ge T),\\
       E[W_*(f)\xi(h)]&=0                            &&(\forall h),\\
       \inf_X \|W_*(f)\|_2&>0,\qquad
       \operatorname{ess\,sup}|W_*(f)|=\infty .
 \end{aligned}}                                                    \tag{2}
$$
第二行即[损失 (5)](loss.md)取强极限。尤其对任一枚固定的非零平面窗，损失除以两倍高度后的强极限在所有切线上都可检出，而且是一个无界真面函数。这里“非线性”只针对零面磁迹的闭线性张成，允许该向量在加入全部正高度的磁线性张成中。

沿任意强度列 $t_j\to+\infty$，可允许切线 $X_j$ 也变化。取[面压强 (4)](pressure.md)中给出局部积分泛函的子列，记归一强场密度为 $\varphi$。该证明的有限染色、相对表及方差上盖全对归一切线一致，故变动切线时仍适用，先在有理强度从 $a_{X_j}(t_j u)/a_{X_j}(t_j)$ 抽出同一个 $\varphi$。它满足
$$
 \begin{gathered}
    \varphi(1)=1,\qquad
     c u^{q_+}\le\varphi(u)\le C u^{q_-}\quad(0<u\le1),\\
   1<q_-=\frac{2}{2-\alpha}\le q_+=\frac{2}{2-\beta}<2 .
 \end{gathered}
$$
$\varphi$ 凸且偶，$\varphi(\sqrt v)$ 凹。这两条件分别给正轴上右导数不小于和不大于左导数，故 $\varphi$ 在正轴为 $C^1$，在零点由小强度幂同样成立。于是对任何固定实 Schwartz 窗 $h$ 有
$$
    \lim_j \frac{t_j}{a_{X_j}(t_j)} E_{t_j f}\xi(h)
                  =\int \varphi'(f(x)) h(x)\,d^2x .                \tag{3}
$$
只须用 $f\pm \delta h$ 控制凸函数的斜率，极限积分的微分由 $\varphi'$ 在有界区间有界保证。

由[反对称导子](velocity.md)，$Bf=-\operatorname{div}(xf)$ 时 $E_{tf}[V(f)+\xi(Bf)]=0$。从多项式恒等式或指数式沿复参数延拓即可，使用二次上盖及全部实指数矩。故由 (1)、(3) 和 $a_{X_j}(t_j)/t_j\to\infty$，
$$
 \boxed{\quad
    \lim_j \frac{t_j}{a_{X_j}(t_j)} E_{t_j f} W_*(f)
        =\int \big[f\varphi'(f)-2\varphi(f)\big]\,d^2x<0 .
 \quad}                                                           \tag{4}
$$
确实 $-Bf-f=f+x\cdot\nabla f$，分部积分的边界项为零。被积函数由根号变量凹性非正。若积分为零，由连续性，在 $|f|$ 取得的每个正值都有 $u\varphi'(u)=2\varphi(u)$。这些值包含 $(0,\max|f|)$。对应解为 $C u^2$，违背小强度下盖。故严格负。抽列反证给 (2) 第一行的统一界。固定一个足够大的 $t$ 后，$e^{t\xi(f)}$ 的二次范数统一有界，而 $a_X(t)$ 统一有正下盖，Cauchy 给第三行的下界。令 $t$ 趋无穷，第一行排除本质有界性。翻号奇性给两向无界。

若取任一有正面积的面动量开集，用 Fourier 支撑在它和其负集中的非零实窗，(2) 给投影非退化。它没有给 $\|W_*(f)\|^2$ 的所需**上**盖。

## 在高斯源下对每个正强度取符号

取 $\phi=(2\pi)^{-1}e^{-|x|^2/2}$，令 $m_t$ 和 $C_t$ 分别为给定真面源 $t\phi$ 后的磁化和连通二点。积分记号允许以分布配对解释。令 $(C_t\phi)(x)=\int C_t(x,y)\phi(y)\,d^2y$。有
$$
 \boxed{\begin{aligned}
    2 E_{t\phi}[(\xi-V)(\phi)]
       ={}&\int |x|^2\phi(x)\big[m_t(x)-t(C_t\phi)(x)\big]\,d^2x\\
          &+\frac t2\iint |x-y|^2 \phi(x)\phi(y) C_t(x,y)\,d^2x\,d^2y
                      \ >\ 0,\qquad t>0 .
 \end{aligned}}                                                    \tag{5}
$$
两项分别非负。FKG 给 $C_t\ge0$，GHS 使正源磁化沿强度凹，故 $m_t\ge t C_t\phi$。二点的非对角正性可不借助逐点严格比较。由 GHS，$0\le C_t\le C_0$ 在非负乘积测试上成立，其中 $C_0$ 的核是局部可积函数。故 $C_t$ 有相同的绝对连续性，且高斯二次对角积分严格正，因 $\xi(\phi)$ 在与原律等价的倾斜下仍非常数。这样 $|x-y|^2$ 的权不会消去全部质量。所有这些比较可先在有限零场背景下加非负源，再由面迹和指数矩传递。

由高斯的 $B\phi=(|x|^2-2)\phi$，得到 $E_{t\phi}V(\phi)=\int(2-|x|^2)\phi\,m_t$。将 $\log E\exp(t\xi(\phi(\cdot-z)))$ 在 $z=0$ 作二阶 Laplace 微分。左端为常数，故
$$
             E_{t\phi} V(\phi)
                 = t\iint x\cdot y\,\phi(x)\phi(y) C_t(x,y)
                                                     \,d^2x\,d^2y .
$$
将两种表达各用一次并用 $2x\cdot y=|x|^2+|y|^2-|x-y|^2$，即得 (5)。另由[逐边正源公式](../../20261211-conformal-locality/choice/magnetic/pressure.md)，$E_{t\phi} V(\phi)>0$。紧支截断可由该稿的 $K_0$ 上盖和固定强度的 Wick 展开去掉。因此每条切线及每个 $t>0$ 都有
$$
              0<\frac{E_{t\phi}V(\phi)}{E_{t\phi}\xi(\phi)}<1 .
$$

(5) 是对 $V-\xi$ 的全强度符号。(2) 中对 $W_*$ 的符号目前只在大强度得出。二者都不等同于[损失稿 (9)](loss.md)的跨高度配对。

补充一条沿源方向的比较。由 t13w [实源伸长 (1)](../../20261211-scale-rigidity/lacunary/real.md)，对任一实光滑紧支窗 $h$，
$$
             E_h V(h)\le2\big(E_h\xi(h)-\log E e^{\xi(h)}\big).
$$
确实 $s\mapsto e^{-2s}\log E e^{\xi(h(e^{-s}\cdot))}$ 非减，在 $s=0$ 微分并用[伸缩恒等式](velocity.md)即可。若 $h\ge0$，GHS 给 $E_h\xi(h)\le 2\log E e^{\xi(h)}$，从而 $E_h V(h)\le E_h\xi(h)$。光滑截断下同一不等式传给 Schwartz 窗。上面的高斯计算给出差额的显式正分解。
