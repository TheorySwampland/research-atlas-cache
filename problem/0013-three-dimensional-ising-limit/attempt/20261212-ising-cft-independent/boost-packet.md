# 指数精度的单团能量中心

采用[小转角 (2)–(4)](boost-test.md)、[位置一阶矩](boost-sum.md)、[实际 Euclidean 与 Lorentz 重构](field.md)和[大尺度谱窗 (1)–(3)](exponential-window.md)的前提。$L$ 是大的正实尺度，$m=1$。本页用实际 Lorentz 群，不把一阶矩的误差反复相乘至高阶。

固定一个水平单位方向，沿它的动量记为 $P_1$，真实 boost 自伴生成元记为 $K_1$，约定
$$
      e^{-iuK_1}H e^{iuK_1}=H\cosh u+P_1\sinh u,\qquad
       e^{-iuK_1}P_1 e^{iuK_1}=P_1\cosh u+H\sinh u .
$$
余下一枚动量不动。与[转角微分 (4)](boost-test.md)同号。以 $K$ 临时指 $K_1$。写 $R_\theta$ 为 Euclidean 的 $(t,x_1)$ 旋转，支撑速度 $(-x_1,t)$。

## 复快度对局部面的作用

给定 $Y$ 是零时实际磁面中半径 $l$ 的二次均方函数，放在 Euclidean 时间 $b>0$ 的读数为 $Y_b$。存在绝对 $c>0$，若
$|\theta|<c b/(b+l+1)$，则
$$
           \boxed{\qquad
              e^{\theta K} e^{-b H} Y
                       =[R_\theta Y_b],\qquad
              \|[R_\theta Y_b]\|\le\|Y\|_{L^2(\pi)} .
                       \qquad}
 \tag{1}
$$
右端取 OS 向量，$l$ 按相对转轴的位置计。证明如下。以[有序 Wightman 管中稠密的点向量](no-even.md#在一个统一角度内的稠密测试)作另一槽，不限磁奇偶且包括真空。其上实际 Lorentz 变换在共同小复快度盘内由各点逐个变换实现，见所引稿的向量值解析论证。为明确符号，在一份时间 $b$ 和位移 $x$ 的因子 $e^{-bH-ixP_1}$ 中，$u=i\theta$ 后为
$e^{-(b\cos\theta-x\sin\theta)H-i(x\cos\theta+b\sin\theta)P_1}$，即上述转角。对实 $u$ 的酉轨道有此复延拓，也就给出了 $e^{\theta K}$ 的谱作用，先将 $K$ 限在有限谱段，再用有界向量值延拓去掉截断。

为了把作用移到第一段规定的局部面上，按[转角 (2)](boost-test.md)在半径 $c b/(b+l+1)$ 内取小一些的盘。旋转各阶 OS 导数有
$j!\,(C(b+l+1)/b)^j\|Y\|_2$
上盖，在小实角处也一致，薄体窗逼近给这条向量解析曲线。对上述稠密向量及其任意次 $K$ 导数，转角导数可在两槽移过，因 Euclidean 旋转和反射，也可对有序点位置先取小窗再取极限。它们构成 $K$ 的核。确实其张成对 $K$ 不变，每个向量有同一较小盘的解析轨道（对固定阶导数可略缩盘）。若亏向量 $w$ 满足与这个限制的伴随本征关系 $\pm i$，则沿任一该向量的实酉轨道，配对在零附近为常数乘 $e^{\pm u}$，由 Taylor 系数即知。轨道在整条实轴局部解析，故等式传到全轴，由有界性只能为零。稠密性排除亏向量。这样逐阶移动导数给实际 $K^j e^{-bH}Y$，由阶乘上盖累加即得 (1)。二次均方上盖是 OS 收缩及 Euclidean 不变性。允许真空分量，$K\Omega=0$。

## 高斯窗内的倾斜

记 $a=(e,p)$ 在固定紧域，$\mathbf Z=(H,\mathbf P)$。先取实际面向量 $Y$ 支在水平原点半径 $\epsilon L$ 内，$0<\epsilon<1$ 固定。平移 $zL$ 和实时间演化 $\tau L$，$z,\tau$ 在固定紧域。定义
$$
          Y_L=e^{-i L(\tau H+z\cdot\mathbf P)} G_L(a)Y .
$$
其中 $G_L(a)$ 是[高斯窗 (1)](exponential-window.md)。对充分小实 $\theta$ 及充分大 $L$，
$$
   \boxed{\quad
     \|e^{\theta K}Y_L\|\le C L^2\,
      \exp\left\{L\left[
         \theta(\tau p_1+z_1 e)
             + C(\epsilon |\theta|+\theta^2)\right]\right\}\|Y\| .
                \quad}
 \tag{2}
$$
$\theta$ 两种符号均可，常数可与 $\epsilon$ 无关。$L$ 的门槛允许随 $\epsilon$ 变。这里的实时间传播取 $e^{-i\tau L H}$，平移一个波包取 $e^{-iLz\cdot\mathbf P}$，故两处同号。

取 $b=C_0\epsilon L|\theta|$，$C_0$ 充分大，使 (1) 可用于近两倍的转角，$\theta=0$ 不必证明。先将 $Y_L$ 写为
$$
           F(\mathbf Z)e^{-bH}Y,\qquad
           F(E,k)=(L/\pi)^{3/2}
                    e^{-i L(\tau E+z\cdot k)}
                    e^{-L[(E-e)^2+\sum_j(k_j-p_j)^2]+bE}.
$$
对于实快度 $u$，左乘 $e^{-iuK}$ 可先在 $F$ 中作上述双曲变换，再让酉群作用于 $e^{-bH}Y$。右式在 $u=0$ 到 $i\theta$ 的复邻域有向量全纯延拓，由 (1) 和复变换的高斯乘子界。用 $K$ 的有限谱截断逐段读回，得到 $Y_L$ 确在 $e^{\theta K}$ 的域。$u=i\theta$ 时，在实能动量变量 $q=(E,k)$ 上，变换后高斯模至多
$$
           (L/\pi)^{3/2}e^{-L|q-a|^2/2+C L\theta^2}.
$$
实时间和平移变换给 $L\sin\theta(\tau k_1+z_1 E)$ 的实指数，末因子代价至多 $b E$。把线性项在 $q=a$ 取值，余下用平方完成，得 (2)。

同一上盖用于在 $a$ 的小实盒上积分的 $F_L(B)$，主线性项取盒内上确界。若输入先在种子区域有支撑，则可在 $O(\epsilon L)$ 的扩大内用[反向局部性 (1)](boost-local.md)取得实际局部 $Y$，对普通（未倾斜）向量只付指数小误差，模上盖固定。**不能直接把这份误差乘无界的 $e^{\theta K}$**。下页只在两份已知可倾斜的近似之间用插值，或者在末端未倾斜的配对中舍去误差。
