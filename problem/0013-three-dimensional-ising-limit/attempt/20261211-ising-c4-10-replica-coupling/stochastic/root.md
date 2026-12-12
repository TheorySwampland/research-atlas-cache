# 倾斜所得方向是径向质量型的一枚根

采用[残差 (1)–(3)](residual.md)的伸缩不变概率、共同磁波和带权倾斜平均，另用 08 [径向联络 (1)–(2)、(7)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)的表示及真长度正半轴上的候选输入。令 $\lambda$ 为真长度，$x=\log\lambda$，采用 $d\lambda$ 的重数坐标。以 $A,C$ 为该稿的角算子与联络型，**本页不以 $A$ 记物理时间算子**。质量型在 $\psi(\lambda)=\lambda^{1/2}v(x)$ 上写成对数轴上的
$$
                     P(p)=p^2+2pC+A,\qquad p=-i\partial_x .
$$
$C$ 只要求为 $\mathcal V_A=\operatorname{Dom}\sqrt A$ 上的连续 Hermitian 型。设
$$
        \gamma=1-\delta,\qquad m_s=m(is),\qquad
                    h_s=\langle e,m_s\rangle,\qquad s>0 .
$$
$e$ 为 [W 的真长度方向](residual.md#两份乘子)，$\|e\|^2=\omega$，在参考 $L^2(c_d R^{2\delta-1}dR)$ 上有
$$
                    (W f)(\lambda)
                  = \sqrt{c_d}\,\lambda^{\delta-1/2} e f(\lambda).
$$

## 两个向量式

在 $\mathcal V_A^*$ 上有
$$
 \boxed{\begin{aligned}
        (A+2i\gamma C-\gamma^2)e&=0,\\
        (A+2i(s+1)C-(s+1)^2)m_s
                                  &=(\gamma^2-(s+1)^2)m_{s+2}.
 \end{aligned}}                                                     \tag{1}
$$
不要求第一行的 $Ce$ 为 Hilbert 向量。事实上取 $\chi$ 光滑紧支于闭半轴且近零为一，$\chi_T(R)=\chi(R/T)$。由[协变平均 (3)](average.md)，
$$
            \|MW\chi_T\|^2
                  =\omega\, T^{2\delta-2}\int |\chi'|^2d\rho
                          \ \longrightarrow0 .
$$
在任一固定正紧长度带内，$W\chi_T$ 的 $\lambda^{-1/2}$ 倍在 $T$ 大时为 $\sqrt{c_d}\,e^{-\gamma x}e$。用真实长度的光滑截断及径向联络稿的紧带局部性，先知 $e\in\mathcal V_A$。具体地，截断后关于 $x$ 有普通一阶导数，按该稿的 $\sqrt{A[v]}\le\sqrt{P(\xi)[v]}+|\xi|\|v\|$ 得到平方可积的角型值。在同一紧带上与任意光滑角型测试配对，质量型趋零，给第一式。

第二式与 08 的长度波证明相同，列出权的换算。用参考输入 $f(R)=c_d^{-1/2}R^{-\delta-s}$ 在 $R\ge1$，近零光滑切至零。它在参考质量平方算子域，作用为 $-f''-(2\delta-1)f'/R$，在 $R>1$ 得 $c_d^{-1/2}(\gamma^2-(s+1)^2)R^{-\delta-s-2}$。此式通过[径向型 (6)](../extension/line.md#共线后的质量型收缩包括近零常数)对紧支测试分部即得，尾项可按幂直接截断。共同磁嵌入 $L_0$ 交织质量平方。对数轴的输入波在正半轴为 $e^{-s x}$，由 [02 的尾部指数 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md#构造)知其像在该半轴为 $e^{-s x}m_s$。放到质量型的 $v$ 坐标再乘 $e^{-x}$，代入 $P(p)$ 得第二式。入域同第一行。

## 只看与首态方向的混合配对

把 (1) 第一行移到左槽，再与第二行相减，得
$$
 \boxed{\begin{aligned}
        2i C(e,m_s)&=(s+\delta)(h_s-h_{s+2}),\\
             A(e,m_s)&=\gamma\big((s+1)h_s-(s+\delta)h_{s+2}\big).
 \end{aligned}}                                                     \tag{2}
$$
符号使用内积第二槽线性，所以第一行移到左槽时 $i$ 取共轭。特别 $h_\delta=q$。假若 $C(e,m_s)=0$ 只在任意一列 $s=s_0+2n$，$s_0>0,n\ge0$ 成立，则 $h_s$ 在这一列为常数。因 $h$ 为有界全纯函数，这列不满足半平面的 Blaschke 求和条件，故 $h$ 恒等于 $q$。此时
$$
       L_0^* W=q I,\qquad
       \|H f\|^2=(\omega-q^2)\|f\|^2,\qquad
       \|M H f\|^2=(\omega-q^2)\int |f'|^2d\rho .
$$
这项假设本身没有给 $\omega=q^2$。若 $q>0$ 且 $\omega=q^2$，则由 $h(i\delta)=q$ 已在上半平面内部达到 $\sqrt\omega$，即使不假定 (2) 的联络项消失，也可按[残差稿](residual.md)得完整长度交织。当前未证明混合联络或剩余直线外分量消失。

## 整个联络列消失时

若更强地 $C e=0$ 在角型对偶中成立，则 $W$ 还交织质量平方，即
$$
           M^2 Wf=W\mathcal A_\rho f,\qquad
             \mathcal A_\rho=\mathcal B\,m^2\mathcal B^*              \tag{3}
$$
对参考算子域成立。证明中要保留零端。先取光滑且紧支在正半轴内部的 $f$，(1) 给 $A e=\gamma^2e$，沿对数轴做两次分部，即给 (3) 的弱式。质量型的另一槽可取任意型域向量，先用长度紧带截断至测试支撑邻域，余项由[紧带型的局部性](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)消失。具体可取光滑函数 $g$ 在 $f$ 支撑上为一、在被舍掉向量支撑上为零，在 $\tfrac12[g(\Lambda),[M^2,g(\Lambda)]]=g'(\Lambda)^2$ 中配对两者，即知交叉项为零。紧带内先与平滑角型向量配对，再沿对数轴平滑得到整个局部型域。故 $Wf$ 在 $M^2$ 算子域。

若 $f$ 在近零为常数而在无穷端消失，先对 $f-f(0)\chi_T$ 作上述计算。$MW\chi_T\to0$，且 $\|\mathcal A_\rho\chi_T\|=O(T^{\delta-2})$。与任意质量型域向量作弱配对后送 $T\to\infty$，得 (3)。最后这族测试是参考算子的核。确实 Gaussian 线性张成在质量平方图中稠密，用质量侧 Laplace 唯一性即可。将每枚 Gaussian 在无穷远截断，再在 $[0,\epsilon]$ 冻结为常数并在 $[\epsilon,2\epsilon]$ 平滑接回，后一步的二阶径向算子误差逐点有界，二次范数为 $O(\epsilon^\delta)$。故图闭包给 (3)。

在 $\omega>q^2$ 时，$H=W-qL_0$ 也交织质量平方，除以 $\sqrt{\omega-q^2}$ 后给出一份位于共同磁空间外的质量等距嵌入。它未必交织长度，因为 $L_0$ 只有一侧长度支撑。这里既未证明 $Ce=0$，也不能仅从内部质量和长度的交织认定 $W$ 还交织静止自旋。
