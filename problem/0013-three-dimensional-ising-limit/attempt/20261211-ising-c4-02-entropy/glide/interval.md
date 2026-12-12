# 固定切线的圆盘读数及原格符号二分

Lacia，ising-02。沿用[原格圆盘矩阵 (1)–(5)](disk.md)的三维最近邻单位耦合、精确临界零场无限体积自由态与候选前提。反向另用 t16w [磁场共形提升](../../20261211-conformal-locality/ward/sum.md)、[球反射 (1)](../../20261211-conformal-locality/radial/space.md)、t13v [欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)、本端[单腿 Kelvin (1)–(3)](../phase/kelvin.md)、[相位的图正交补](../phase/condition.md#图的正交补)及[时间轴图 (2)–(3)](../axis.md#时间轴的比较图)。不假定增广菱形网整体已有共形模群。

## 结论

设一枚实际切线 $X$ 有尺度律，磁维数 $\Delta\in(1/2,3/4)$，轴距一二点为一。记 $R_s$ 为[圆盘稿末节](disk.md#解限)增广菱形 $\mathcal A_s$ 的真空图第一块，菱形上下顶点为 $2s e_0,0$。则
$$
 \boxed{\quad
       \langle\psi_1,(2R_s-1)\psi_1\rangle
          =-\frac{\Gamma(\Delta+1/2)^2}{\pi\Gamma(2\Delta)}
              \int_0^{1/(2s)}(1+u^2)^{-\Delta-1/2}du .
         \quad}                                                     \tag{1}
$$
取[圆盘稿](disk.md)的原格 $Z_{n,R}$，保留 $N=n^4$，令 $z_n=\limsup_{R\to\infty} Z_{n,R}$。由 (1) 得到如下二分。

* 若完整 C 成立，则以唯一切线的 $\Delta$ 计，
  $$
        z_n=-\frac{\Gamma(\Delta+1/2)^2}{2\pi\Gamma(2\Delta)}
                              \frac1n+O(n^{-3/2}) .
                                                                    \tag{2}
  $$
* 若完整 C 失败，则 $\lim_{n\to\infty}z_n>0$。

因此无限多个 $n$ 上 $z_n<0$ 与完整 C 等价，较弱的 $\liminf_n z_n\le0$ 也等价。没有证明实际原格取哪一支。

## 增广圆盘的单腿相位

取 $r>0$ 和 $B\in\mathcal M(D_r)$，其中圆盘时间为零。令
$$
       F_B(z)=\langle\psi_{\bar z},B\Omega\rangle,\qquad
       K_B(w)=
       \begin{cases}
           w^{-2\Delta}F_B(1/w),&w>0,\\
           |w|^{-2\Delta}\overline{F_{B^*}(-1/w)},&w<0 .
       \end{cases}
$$
此处 $\psi_z(E)=e^{-zE}$。任取 $S>r$，在[欧氏替身](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)中可将读数支撑放入欧氏实球 $B_S$。确实取 $r<r_1<r_2<r_3<S$，将该稿上、下半壳改为半径 $(r_1,r_2)$，平面缓冲改为半径 $(r,r_3)$。盘内记录和半壳有正距，半壳和盘外剩余记录也有正距，故各条件密度仍有双向界，允许依赖全部间隔。两半壳条件分解、秩一因子及外部真实面插入不变，使用 $s>S$ 的真实面即可。由[双向代换 (3)](../phase/kelvin.md#欧氏数据)，有同一枚 $B_S$ 内有界读数 $Z_B$ 使
$$
             K_B(w)=|w|^{-2\Delta}
                      E[Z_B X(w^{-1}e_0)]\qquad(0<|w|<1/S).
$$

以球反射 $j_S(x)=S^2x/|x|^2$ 和对应场作用 $U_{j_S}$ 定义球内反射内积。对实 $|w|<1/S$，令 $u(w)$ 为 $X(S^2w e_0)$ 在此反射空间中的向量。以球内小窗取极限即可，因内积只读与反演点分离的二点。原点也可按下面的连续 Gram 核取极限。反射内积右线性，有
$$
 \begin{aligned}
        \langle u(v),u(w)\rangle_{\rm rad}
                       &=S^{-2\Delta}(1-S^2vw)^{-2\Delta},\\
                  K_B(w)&= S^{2\Delta}
                              \langle\overline{Z_B},u(w)\rangle_{\rm rad}.
 \end{aligned}
$$
第一式用反射因子 $(S^2v^2)^{-\Delta}$ 与外内点距离 $|v^{-1}-S^2w|$，第二式将反射移到右侧。Gram 核的正幂级数把 $u(w)$ 的闭张成等距送到序列
$$
             \left(S^{-\Delta}
               \sqrt{(2\Delta)_k/k!}\,(Sw)^k\right)_{k\ge0}
$$
的闭张成，故 $K_B$ 在 $|w|<1/S$ 有同一份全纯延拓。因 $S>r$ 任意，[Kelvin 稿 (2)](../phase/kelvin.md#精确半径)的两侧相位均对 $t>r$ 成立。没有要求替身范数在 $S\downarrow r$ 有统一上盖。

## 两条半轴的图相交

记 $\mathcal L$ 为时间轴点波闭张成，在能量坐标就是
$$
       L^2\big(\mathbb R_+,E^{2\Delta-1}dE/\Gamma(2\Delta)\big).
$$
对开区间 $J$，$\mathcal G_J$ 表由
$(\xi_f,\overline{\xi_{\bar f}})$ 生成的闭比较图，$f\in C_c^\infty(J)$，$\xi_f(E)=\int e^{itE}f(t)dt$。对 $\mathcal A_s$ 的真空图 $\mathcal G$，令 $P$ 为两槽到 $\mathcal L\oplus\overline{\mathcal L}$ 的正交投影，则
$$
      \mathcal G_{(0,2s)}
        \subset\mathcal G,\qquad
      P\mathcal G\subset
            \mathcal G_{(0,\infty)}\cap\mathcal G_{(-\infty,2s)}
                        =\mathcal G_{(0,2s)} .                    \tag{3}
$$
首式是内部磁窗的真空波逼近，按[轴图稿 (2)](../axis.md#时间轴的比较图)即可。第二式将上一节取 $r=s$ 并把圆盘中心平移到 $s e_0$。在所有负时间测试上，距盘心的时间差严格大于 $s$，一侧相位正给[比较半轴图正交补](../phase/condition.md#图的正交补)对该菱形真空图的正交性。另一侧对大于 $2s$ 的时间测试成立，或绕 $s$ 作时间反射，给另一半轴图。

为证末项相交，把 $(b,\bar h)$ 两槽拼到整实能量轴，正半轴为 $b(E)$，负半轴为 $\overline{h(-E)}$，权为 $|E|^{2\Delta-1}/\Gamma(2\Delta)$。于是 $\mathcal G_J$ 恰为 $J$ 内光滑紧支函数的 Fourier 变换闭包。此范数收敛蕴涵分布收敛，因为逆权在零附近可积。故相交中任一向量的逆 Fourier 分布支在 $[0,2s]$。以 $s$ 为中心向内作小比例压缩，再与足够小的光滑概率核卷积，得到 $(0,2s)$ 内紧支光滑逼近。确实前者在加权谱空间中为常数倍伸缩及线性相位，强连续，后者由 Fourier 乘子的支配收敛成立。得 (3)。特别真空图投影在这两槽上就是区间图投影。

## 区间内积

在 $\mathcal L$ 令 $h_z(E)=e^{izE}$，$\Im z>0$。由 Gram 核 $[-i(w-\bar z)]^{-2\Delta}$，
$$
          h_z\longmapsto (1-z/(2s))^{-2\Delta}
                               h_{z/(1-z/(2s))}
$$
给出酉算子。幂在 $z<2s$ 的实边取正值，等距性由核恒等式，满射由上半平面自同构。它和其共轭分别作用于两槽，把 $\mathcal G_{(0,2s)}$ 送到 $\mathcal G_{(0,\infty)}$。在实开区间作变量代换，权和 Jacobian 都是实正的，且紧支光滑测试双向传递。边值代换可先同任一 $h_w$ 配对，再用能量波稠密性。

令 $b=[1+1/(4s^2)]^{-1}$，$a=b/(2s)$，则 $i$ 送到 $-a+ib$，相应波的外乘因子模平方为 $b^{2\Delta}$。按[轴图稿 (3)](../axis.md#单一标量及等号)，半轴第一块为普通酉伸缩生成元 $D_0$ 的 $(1+e^{-2\pi D_0})^{-1}$。乘谱密度平方根改成无权能量轴后，这是正时间 Fourier 投影 $\Pi$ 压到正能量半轴。令
$$
       f(E)=\mathbf1_{E>0}
                 E^{\Delta-1/2} e^{-bE}/\sqrt{\Gamma(2\Delta)} .
$$
对实波 $f$，$2\Pi-1$ 的期望为零。乘 $e^{-iaE}$ 后，正时间质量恰减少原来的 $[0,a]$ 时间质量，故
$$
 \begin{aligned}
    \langle\psi_1,(2R_s-1)\psi_1\rangle
       &=-\frac{b^{2\Delta}}{\pi}
                 \int_0^a\left|\int_0^\infty e^{-itE} f(E)dE\right|^2dt\\
       &=-\frac{b^{2\Delta}\Gamma(\Delta+1/2)^2}{\pi\Gamma(2\Delta)}
                       \int_0^a (b^2+t^2)^{-\Delta-1/2}dt .
 \end{aligned}
$$
取 $u=t/b$ 即为 (1)。

## 原格误差

把[圆盘稿 (3) 前](disk.md#真实时间只作用于一枚点波)的误差从 $C/n$ 改进为 $C n^{-3/2}$。令 $g(t)=t^{1+in}$，在零点补零。对 $t>0,\ x\in[0,1]$，
$$
        |g(x)-g(t)-g'(t)(x-t)|
                           \le C n^2 (x-t)^2/t .
$$
若 $|x-t|\le t/2$ 用二次导数，其余用 Lipschitz 界。取 $x$ 为参数 $t$ 的二项比例，得 $|p_n(t)-g(t)|\le C n^2/N$。又 $|p_n(t)|\le t$，故在 $N=n^4$ 时
$$
        |p_n(t)-g(t)|\le C n^{-3/2}t^{1/4}.
$$
而 $\|T_R^{1/4}\sigma_0/g_R\|^2\le G(\lfloor R/2\rfloor e_0)/G(Re_0)\le C$，用一步转移的正性和共同幂。由图投影压缩，$Z_{n,R}$ 和 $Z'_{n,R}$ 一致相差 $O(n^{-3/2})$。

若 C 成立，轴距一归一的切线只有一枚，且有尺度律。[圆盘稿 (5)](disk.md#解限)与 (1) 的大 $s$ 展开给 (2)。若 C 失败，按该稿末式及[单点判据 (1)](tilt.md#结论)，$z_n$ 极限严格正。两支都只在 $R$ 取完上极限后令 $n\to\infty$。
