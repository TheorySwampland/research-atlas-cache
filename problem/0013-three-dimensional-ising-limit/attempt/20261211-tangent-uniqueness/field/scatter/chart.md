# 反向转动谱的二维坐标

本页在固定三维最近邻、单位耦合、精确临界、零场、无限自由态的一条实际磁切线 $X$ 上，取两枚非零非负光滑紧支体窗 $f,g$。假设 01 端[带标矩阵 (1)–(2)][marker]、t16y [远端严格 Rayleigh (1)][remote] 和本端[反向转动谱 (1)–(3)][split]。均为候选。令 $T,b$ 为该矩阵表示，块依次属于 $f,g$，采用远端磁标。令
$$
      C(x,y)=T+\operatorname{diag}(x I,-y I),\qquad x,y>0 .
$$
记 $u=x/y$。若 $\Lambda(x,y)$ 是 $C$ 在零附近的特征值，$P(x,y)$ 是其谱投影，以下用
$$
      b^*\delta_0(C)b\,dx\,dy=(b^*P b)\delta_0(\Lambda)\,dx\,dy
$$
表示根曲线上的正测度，无根处取零。右边的 $\delta_0(\Lambda)$ 按弧长除以法向梯度的绝对值定义。则
$$
      \boxed{\quad d\rho_{X;f,g}(u)
           =(x/y)_*\left[\frac{2u}y b^*\delta_0(C)b\,dx\,dy\right].\quad}  \tag{1}
$$

## 法向与换元

用[带标矩阵][marker]的 $M,H,J$，在 $W=\operatorname{diag}(-1/x,1/y)$ 上有
$$
       J(-f/x+g/y)=-b^* C(x,y)^{-1}b .
$$
$T$ 紧，故在正象限的每点，零若在谱中必是有限重孤立特征值，且对应 $M(-f/x+g/y)=0$。由[远端严格性][remote]，这个零点在 $x,y$ 两个方向均简单，$H$ 不为零。故零特征值简单。可将算子在零空间及其正交补上分块，余块局部可逆，Schur 补在原点为零矩阵。若零空间维数为 $k$，行列式至少消失 $k$ 阶。这里若直接用 $\det_2$，只须对 $I-TW$ 作局部有限秩消元，有限秩因子与 $\det_2$ 的乘法误差是无零指数。也可用更短的理由，式 (1) 所引带标行列式在 $M=0$ 时加秩一项使其非零，故原核维数至多一。

取单位核向量 $h=(h_1,h_2)$，则
$$
         \partial_x\Lambda=\|h_1\|^2,\qquad
         -\partial_y\Lambda=\|h_2\|^2 .
$$
两者严格正。确实若其中一个为零，对应的坐标改变后原向量仍在核中，与单根性矛盾。以下可取任一坐标作参数。

在[反向谱构造 (3)][split]中改用 $\xi=1/s$，令 $x=\xi\sqrt u,\ y=\xi/\sqrt u$。于是
$$
       Q\big(s(wg+w^{-1} f)\big)\big|_{w=i\sqrt u}
                   =-i b^* C(x,y)^{-1}b .
$$
固定 $\xi$ 时，$\Lambda_u=(x\|h_1\|^2+y\|h_2\|^2)/(2u)>0$。故该 $Q$ 在 $w=i\sqrt u$ 的留数为 $(b^*P b)/(2\sqrt u\,\Lambda_u)$。原构造中 $\nu_s$ 的相应原子等于留数乘 $2/(1+u)$，而 $\rho$ 的外因子为 $2u(1+u)$。总和恰写为
$$
             2\sqrt u\, b^*\delta_0(C)b\,d\xi\,du .
$$
雅可比 $|\partial(x,y)/\partial(\xi,u)|=\xi/u$，得到 (1)。在任一正紧矩形上局部构造与有限覆盖足够。对非负测试用单调扩张即可。

## 两个独立的剂量尺度

任选 $\lambda,\mu>0$，作坐标
$$
 \begin{gathered}
      x=\lambda X_1,\quad y=\mu X_2,\quad
      X_j=\tan(\theta_j/2),\quad 0<\theta_j<\pi,\qquad
      D=\operatorname{diag}(X_1 I,-X_2 I),\\
      A=\operatorname{diag}(\lambda^{-1}I,\mu^{-1}I),\quad
      B=A^{1/2}TA^{1/2},\quad r=A^{1/2}b,\quad
      L=(I+iB)^{-1},\quad U=2L-I,\quad v=Lr,\\
      Z=(I+iD)(I-iD)^{-1}
        =\operatorname{diag}(e^{i\theta_1}I,e^{-i\theta_2}I).
 \end{gathered}
$$
因 $B+D=A^{1/2}CA^{1/2}$，有 $b^*C^{-1}b=r^*(B+D)^{-1}r$，取沿同一横坐标的极点质量可知两式中 $\delta_0$ 版本也相同。定义
$$
          d\eta=r^*\delta_0(B+D)r\,d\theta_1 d\theta_2 .
$$
对二维坐标附加任一局部权截断后，$(1+u)^{-3}d\rho$ 在该片的贡献就是下式向 $u=\lambda X_1/(\mu X_2)$ 的推前，
$$
       \boxed{\quad
         \frac{2\lambda u}{X_2(1+u)^3}
                      X'_1 X'_2\,d\eta .
         \quad}                                                      \tag{2}
$$
其中 $X'_j=(1+X_j^2)/2$。

取 $h\in\ker(B+D)$，令 $k=(I-iD)h$，则 $U k=Z k$。可令 $\|k\|=1$，不用再使 $\|h\|=1$。有
$$
        r^*h=v^*Z k,\qquad
        \langle h,\partial_{\theta_1}D\,h\rangle=\|k_1\|^2/2,\qquad
        -\langle h,\partial_{\theta_2}D\,h\rangle=\|k_2\|^2/2 .
$$
故固定 $\theta_1$ 时在每枚根 $\theta_2$ 的条件质量为
$$
       \boxed{\quad
          \frac{2|v^* Z k|^2}{\|k_2\|^2}
        =\frac{2|v_1^* e^{i\theta_1} k_1+
                     v_2^* e^{-i\theta_2}k_2|^2}{\|k_2\|^2} .
              \quad}                                                  \tag{3}
$$
这里条件质量以 $d\theta_1$ 为底，交换两坐标则分母变为 $\|k_1\|^2$。将平方展开，两个平方项定义 $\eta_1,\eta_2$，交叉项定义实有号测度 $\eta_\times$。这三者均与选择哪一坐标作底无关，因为更换分母正是曲线换元。分解本身允许依赖所选 $\lambda,\mu,T,b$。

## 一元酉矩阵

写 $z=e^{i\theta_1}$，令
$$
        R(z)=(z-U_{11})^{-1},\qquad
        S(\theta_1)=U_{22}+U_{21}R(z)U_{12}.
$$
$U-I$ 为 Hilbert–Schmidt 算子。若 $z\ne1$ 时 $z-U_{11}$ 不可逆，则 $U_{11}$ 有单位模特征向量，酉性给 $U_{21}$ 在该向量上为零。因此在第一坐标固定后第二坐标任意均有根，与严格性矛盾。故 $R$ 在整段上存在。$S$ 酉且为恒等加紧算子，确实
$$
         U\binom{R(z)U_{12}l}{l}
                  =\binom{zR(z)U_{12}l}{S(\theta_1)l}
$$
给等距性，紧扰动给满射。$e^{-i\theta_2}$ 为 $S$ 的特征值恰等价于 $(\theta_1,\theta_2)$ 有根，$l$ 可取为 $k_2/\|k_2\|$。由 (3)，对任意非负可测函数 $F$，
$$
       \boxed{\begin{aligned}
          \int F\,d\eta_2
           &=2\int_0^\pi v_2^* F(\theta_1,\arg_- S(\theta_1))v_2
                                                            \,d\theta_1,\\
          \frac{d(\operatorname{pr}_1)_*\eta_2}{d\theta_1}
           &\le2\|v_2\|^2.
       \end{aligned}}                                                \tag{4}
$$
第一式用谱演算，函数在 $e^{-i\theta_2}$ 的开下半圆以外延为零。交换两块并把圆周方向互换给 $\eta_1$ 的同式。在任何区域 $A$ 上有
$$
        |\eta_\times|(A)\le 2\sqrt{\eta_1(A)\eta_2(A)} .             \tag{5}
$$
更精确地，固定 $\theta_1$ 先对所有 $\theta_2$ 求和，该交叉项的绝对质量至多
$$
                4\|v_1\|\|v_2\|\|R(z)U_{12}\| .
                                                                    \tag{6}
$$
这是由 (3) 将 $k_1$ 写作 $R(z)U_{12}k_2$，再在 $S$ 的正交特征系上作 Cauchy。

原式 (1) 的独立版本可对两条直根族分别计算，不需在相交处使用单根论证。把 $T$ 的非对角块置零，$b$ 保持原值。按[射线分解][pole]，正负倒根的标量谱质量各占一半，零谱上无标量质量。竖直根族从 (1) 得到 $(\int f)du$，水平根族得到 $u(\int g)du$。在 (2)–(4) 的独立版本中也是分别计算两块，此时 $S$ 恒为独立第二块的酉矩阵，交叉项为零。

[marker]: ../../../20261211-c4-01-dilation-order/polar/marker.md
[remote]: ../../../20261211-scale-rigidity/zero/remote.md
[split]: ../sector/split.md
[pole]: ../sector/pole.md#对两团谱分别求边界首项
