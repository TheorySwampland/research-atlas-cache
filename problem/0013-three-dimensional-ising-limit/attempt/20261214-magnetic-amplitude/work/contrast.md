# 只测一个方向的磁差也能按白噪声量级恢复磁场

取[磁圆柱](cylinder.md)的非高斯固定端、球面传递、[首奇秩一][rank]、[短磁对 (3)][pair]及所列候选前提。以下是该固定端的结果。可在体内工作，也可只在[一张平面][plane]上工作。写 $D=3$ 或 $2$，$p_D=D-2\Delta$，两种情形均有 $0<p_D<2$。把相应磁场或磁迹都记作 $X$，二点为 $|x|^{-2\Delta}$，$W$ 是同维独立标准白噪声。

## 一个方向的一条差

固定单位向量 $e$。给定 $\epsilon>0$，全部数据只有
$$
      Y_\epsilon(x)= X(x)-X(x+\epsilon e)+\epsilon^{p_D/2} W(x).
                                                                    \tag{1}
$$
按分布读。存在常数 $C<\infty$，以及平移协变、只用距 $x$ 至多 $C\epsilon$ 数据的三次多项式估计 $Z_\epsilon(x)$，使对每个实光滑紧支窗 $f$
$$
      \boxed{\displaystyle
          E|Z_\epsilon(f)-X(f)|^2\le C\epsilon^{p_D}\|f\|_2^2 .}        \tag{2}
$$
多项式只作用在有限枚磨光窗上，系数允许依赖固定端。也可只观测包含支撑及其上述缓冲的区域。尺度 $\epsilon=1$ 时，这就是说任意紧支磁窗的后验剩余协方差在平均后由常数乘单位算子上盖。对大尺度窗口，零频的线性丢失在三次统计上可以恢复。

只用线性估计时，全空间数据的最小误差谱为
$$
        \frac{1}{k_D^{-1}|\xi|^{p_D}
                  +\epsilon^{-p_D}|1-e^{i\epsilon e\cdot\xi}|^2},
      \qquad \widehat K(\xi)=k_D|\xi|^{-p_D}.
$$
这由谱投影或配方得到。它在零点仍等价于未观测谱，故即使不要求局域性也没有 (2)。

## 差分窗的首奇系数

记 $\sigma(\infty)$ 为无穷远磁点，$E[\sigma(\infty)X(x)]=1$。选非负实光滑小窗 $\phi$，质量一。设
$$
        k(f)=E[\sigma(\infty)X(f)^3]
                       -3\!\left(\int f\right) E[X(f)^2].
$$
有 $k(\phi)<0$。确实四阶累积量由 Lebowitz 非正。若两点接近、第三点仍分开，前两腿的真空项消去后，由[短磁对][pair]或球面谱的最低偶能量 $e_0>2\Delta$，四阶累积量趋于负的两倍剩余距离的负 $2\Delta$ 次幂。可在 $\phi$ 严格正的区域选取这种构形，得到严格性。用球面谱时，可在两近点外取一张同比小球，扣掉真空后传到固定大小球面，得 $O(\rho^{e_0-2\Delta})$，$\rho$ 为两近点间距。平面上也同样适用，碰撞由 Wick 上盖控制。

选充分大的固定整数 $L$，取
$$
       \psi=\phi-\tfrac12\tau_{Le}\phi-\tfrac12\tau_{-Le}\phi.
$$
则 $\int\psi=0$，且 $k(\psi)\ne0$。事实上 $L\to\infty$ 时 $k(\psi)\to(3/4)k(\phi)$。三组都分开时，由伸缩给混合项 $O(L^{-2\Delta})$。若一组两点，先按 $L$ 换单位，再对近对作上面的真空扣除，累积量仍为 $O(L^{-2\Delta})$。后面固定这样一枚 $\psi$。

## 同一跳长实现多个尺度

写 $\psi_{\delta,x}(y)=\delta^{-D}\psi((y-x)/\delta)$。对每个固定正整数 $j$，$\delta=j\epsilon$。将 (1) 用 $\phi_{\delta,x}$ 及其沿 $e$ 的整数步平移读出，沿正、负方向各累加 $Lj$ 步并取半和，得到
$$
        Z_{\delta,x}^{\,0}=\delta^\Delta X(\psi_{\delta,x})
                                                  +N_{\delta,x}.
$$
负方向的和须反号，即由 $X(x)-X(x-\epsilon e)$ 起算。$N$ 为这些报告的噪声部分，有共同的 $\delta^\Delta$ 因子。对固定 $j$，其方差与 $\epsilon,x$ 无关，且它独立于 $X$。令
$$
    A_{\delta,x}=
       \frac{\delta^{-\Delta}}{k(\psi)}
       \left[(Z_{\delta,x}^{\,0})^3-
            3 E[(Z_{\delta,x}^{\,0})^2]Z_{\delta,x}^{\,0}\right].
$$
给定 $X$ 对噪声平均后，所得正是相同公式去掉噪声并改用无噪方差的结果。它在换单位到 $\delta=1$ 后的首奇投影为 $S=[\sigma(0)]$。这里按无穷远一腿的配对确定投影，采用首奇空间单重。对两支撑不交的噪声表，给定原场后两端可分别平均，不要求同一端各个尺度的噪声独立。

## 消去低于白噪声门槛的其余能量

设 $\Lambda$ 为球面上翻号奇且 $\Delta<d\le D/2$ 的能级，按不同值只计一次。取 $j=1,2,4,\ldots,2^{|\Lambda|}$，选实数 $w_j$ 使
$$
      \sum_j w_j=1,\qquad
      \sum_j w_j j^{d-\Delta}=0 \quad(d\in\Lambda).
$$
例如以 $w_{2^i}$ 为系数的多项式取根 $2^{d-\Delta}$，在一处定值为一。定义
$$
              Z_\epsilon(x)=\sum_j w_j A_{j\epsilon,x},\qquad
              D_\epsilon(x)=Z_\epsilon(x)
                        -\sum_j w_j X(\phi_{j\epsilon,x}).
$$
先看 $E[D_\epsilon(x)\mid X]$。围绕 $x$ 取半径为 $C_0\epsilon$ 的球，使所有窗严格位于内部。每一对差在 $\Delta$ 处投影都为零。在固定的外球上读第 $j$ 档的能量 $d$ 投影，相对第一档恰多乘 $j^{d-\Delta}$，由[径向传递][rad]直接换单位。故和式在 $D/2$ 及以下的投影全零。余谱有统一下界 $d_+>D/2$。

每枚 $D_\epsilon(x)$ 二次范数为 $O(\epsilon^{-\Delta})$，由磁窗六阶矩及固定噪声方差。若 $|x-y|$ 大于一固定倍的 $\epsilon$，两端先分别积掉噪声，再各自向半径 $|x-y|/3$ 的球面预测。由真面分隔以及上一段的余谱，
$$
   |E[D_\epsilon(x)D_\epsilon(y)]|
       \le C\epsilon^{-2\Delta}
                    (1+|x-y|/\epsilon)^{-2d_+} .                    \tag{3}
$$
小距直接用二次范数补齐。故 $D_\epsilon(f)$ 的方差至多 $C\epsilon^{p_D}\|f\|_2^2$。最后用
$$
       |\xi|^{-p_D}
          \left|\sum_j w_j\widehat\phi(j\epsilon \xi)-1\right|^2
                    \le C\epsilon^{p_D},
$$
因 $p_D<2$。即得 (2)。这也解释了为什么只要有限张表，未曾要求第二奇能量本来就在 $D/2$ 以上。

(2) 控制的是普通均方误差。它不把无穷远三次**有号**读数连续地传过任意增大的支撑，也还没有给差分报告的完全屏蔽。

[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[pair]: ../../20261213-bridge-entropy/work/quartic.md
[rad]: ../../20261211-conformal-locality/radial/space.md
[plane]: ../../20261211-tangent-uniqueness/fk/trace.md
