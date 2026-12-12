# 任意小固定密度下的交叉谱变号

ising-04，Lacia。采用[平面固定密度](density.md)、[全矩与条件矩](noise.md)及[切缝酉角度 (1)–(3)](twist.md)的题定模型和候选输入。在没有星的位置对谱标号另行独立补公平号，即可在任意小的固定密度得到显式的局部极限。若 C 不成立，某枚非负模板即使在此弱密度下仍有严格负的极限谱质量，且有某个固定偶矩为负。结论不要求看到实角度配对的模超过一。

## 一枚模板和整数表

沿用[同一键镜上的试验](plane.md#在两半格分别加星)，每次整张表只选一枚固定非负枚举模板 $f$。$R\le S$，$H=\lceil e^S\rceil$，$n=\lfloor\sqrt\mu/c_H\rfloor$，$N=n^2$，$I$ 为有类位置。$|I|/N\to0$。取[切缝稿 (1)](twist.md#一条切缝)在 $I$ 上的有号表，将 $N-|I|$ 个独立公平符号添入后再求所有标号的和。即在 $k=-N,-N+2,\ldots,N$ 上定义总质量一的实有号表 $p_N$，其变换为
$$
  \begin{aligned}
   \Psi_N(z)&=\sum_k p_N(k)e^{-\mathrm i z k/\sqrt N}\\
       &=[\cos(z/\sqrt N)]^{N-|I|}
             E_*\prod_{i\in I}
               [\cos(z/\sqrt N)+c_\beta Y_i\sin(z/\sqrt N)] .
  \end{aligned}                                                      \tag{1}
$$
这里 $Y_i=\sigma_{x_i}-\sigma_{\Theta x_i}$，$c_\beta$ 为切缝常数。补公平号只是在表上作普通卷积，不改变原图和改图。$p_N$ 也是整张未补表先忘掉 $I^c$ 上的所有结果，再令这些坐标取独立公平号所得。因此总变差质量不会超过未忘掉标号时的全表上盖。

沿 $X_R\Rightarrow Z_1,X_S\Rightarrow Z_2,X_H\Rightarrow X$ 的任一联合子列，令
$$
       d_f=L_{Z_1}(f)-L_{Z_2}(f),\qquad
        A=c_\beta\sqrt\mu\,a_0 d_f\,X_\Sigma(\mathbf1_B),
                     \qquad B=(0,1)^2 .
$$
则存在 $\mu_0>0$，对每个固定 $0<\mu\le\mu_0$，有
$$
 \boxed{\begin{aligned}
     \Psi_N(z)&\longrightarrow e^{-z^2/2}E_X e^{z A}
                                 &&\text{在任意复紧盘一致},\\
     p(y)&=\frac{e^{-y^2/2}}{\sqrt{2\pi}}\,
                       E_X\!\left[e^{A^2/2}\cos(y A)\right],\\
     \sup_{k\equiv N\ ({\rm mod}\ 2)}
            \left|\frac{\sqrt N}{2}p_N(k)-p(k/\sqrt N)\right|
                          &\longrightarrow0 .
 \end{aligned}}                                                      \tag{2}
$$
表外 $p_N$ 为零。对任意固定 $b>0$，还有 $\sqrt N\,|p_N(k)|\le C_b e^{-b |k|/\sqrt N}$。因而所有固定阶有号矩及总变差质量都收敛到该密度的相应值。$\mu_0$ 可对已固定的整个归一模板表统一取，限于每枚模板先固定后放大半径。

若 $d_f=0$，$p$ 为标准高斯密度。若 $d_f\ne0$，$p$ 在一段开区间严格为负，且有某个固定整数 $j\ge1$ 使
$$
                   \int_\mathbb R y^{2j}p(y)\,dy<0 .                 \tag{3}
$$
于是任取上述固定 $\mu$，
$$
 \boxed{\begin{aligned}
      \text{完整 C}
           &\Longleftrightarrow\
          \forall f,\quad
            \lim_{R\to\infty}\sup_{S\ge R}
                             \sum_k(-p_N(k))_+=0\\
           &\Longleftrightarrow\
          \forall f,\ \forall j\ge1,\quad
              \lim_{R\to\infty}\inf_{S\ge R}
                      \sum_k (k/\sqrt N)^{2j} p_N(k)\ge0 .
 \end{aligned}}                                                      \tag{4}
$$
$f$ 遍历[固定枚举表](dimer.md#几何)。可只取 $S\ge R^2$。负矩的阶数允许依赖 $\mu$ 和所取联合子列。不能把它预先固定为二阶。

## 极限和频率尾

写 $W_1=N^{-1/2}\sum_{i\in I}Y_i$。由[平面全矩 (5)](noise.md#对正星表的读法)，$W_1$ 趋于 $\sqrt\mu\,a_0d_f X_\Sigma(\mathbf1_B)$。在固定复紧盘内
$$
       \sum_{i\in I}\log(1+c_\beta Y_i\tan(z/\sqrt N))
                         =c_\beta z W_1+o(1)
$$
逐样本一致，因为 $|I|/N\to0$。余弦的 $N$ 次幂趋于 $e^{-z^2/2}$。[固定密度实指数矩 (4)](density.md#算出无星位置的贡献)给出 (2) 第一行。这里只用实指数矩上盖，未用复零点速度。

为得到局部极限，需要比逐点更强的上盖。确有一个统一常数 $C$，使
$$
   E_*e^{u W_1}\le \exp(\tfrac12 u^2 D_N),\qquad
                        \limsup D_N\le C\mu,\qquad u\in\mathbb R.    \tag{5}
$$
取 $D_N$ 为把 $W_1$ 中的自旋系数改成绝对值后的二次矩。Wick 和 GKS 给首式。同站项至多 $4|I|/N$。异站项按[两标号 (2)](sheet.md#陈述)，绝对系数单胞的磁荷至多 $C/c_L$，按大块散开后总密度有统一上盖。平面近对行和按[平面稿 (4)](plane.md#证明)处理，故异站费用至多 $C N c_H^2+o(1)$。其中极限上盖的 $C$ 与固定 $\mu$ 无关。

对任意固定 $b$，在 $z=s+\mathrm i y$，$|y|\le b$，$|s|\le\pi\sqrt N/2$，有
$$
                      |\Psi_N(z)|\le C_b e^{-c s^2}                \tag{6}
$$
对充分晚的表成立。先取小的固定 $q_0>0$。若 $|s|\le q_0\sqrt N$，$\tan(z/\sqrt N)$ 的实部绝对值至多 $C|s|/\sqrt N$，虚部至多 $C_b/\sqrt N$。取 $q_0$ 充分小，局部每枚因子满足
$$
     |1+c_\beta Y_i\tan(z/\sqrt N)|
         \le \exp(c_\beta Y_i\Re\tan(z/\sqrt N)+C_b/N).
$$
这是在 $1+\Re(\cdot)\ge1/2$ 时先估虚部的平方。又有
$$
       |\cos(z/\sqrt N)|^N\le C_b e^{-c_1 s^2}
$$
由 $\cos^2(s/\sqrt N)+\sinh^2(y/\sqrt N)$ 即得。代回 (1)，用 (5) 使增加的指数至多 $C D_N s^2$。取 $\mu_0$ 小于相应固定阈值，得 (6)。若 $q_0\sqrt N\le|s|\le\pi\sqrt N/2$，未用位置的每枚余弦模至多某固定 $\alpha<1$。其余位置各因子有界，且 $|I|=o(N)$，故有 $O(e^{-c_2N})$ 上盖，仍得 (6)。常数 $c_1$ 及 $\mu_0$ 不随预先固定的 $b$ 变化。

对 $k$ 与 $N$ 同奇偶，逆变换为
$$
      \frac{\sqrt N}{2}p_N(k)=
        \frac1{2\pi}\int_{-\pi\sqrt N/2}^{\pi\sqrt N/2}
                             e^{\mathrm i s k/\sqrt N}\Psi_N(s)\,ds .
$$
按 (6) 得对应连续逆变换的一致逼近，误差上盖只用 Fourier 一次范数。将积分线移到虚部 $\operatorname{sgn}(k)b$，两端因同奇偶性抵消，给出指数尾。由 (5) 取限再减小 $\mu_0$，保证 $E_X e^{A^2/2}<\infty$，故可对高斯 Fourier 积分先完成平方，取实部即为 (2) 的 $p(y)$。得到全部固定阶矩、总变差质量收敛。$p$ 自身也有任意给定速率的指数尾。

## 面正窗的实零点

简证 $T=X_\Sigma(\mathbf1_B)$ 的特征函数有非零实根。用平面内方格分割为 $k^2$ 片 $B_j'$。各片面磁窗方差至多 $C k^{-4+2b_*}$，$b_*<3/4$ 为滑动上幂。由原格 Wick 得各片实对数指数矩上盖为该方差乘实参数平方的一半。按两个坐标模一个充分大的固定整数分色，同色各片相隔大于片宽的固定大倍数。由[内外相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)，同色任意非负乘积期望由各自期望乘积再乘 $C^{k^2}$ 上盖。在原格逐处给定剩余记录即可，固定分割后传到实际面迹。不同颜色用 Hölder。因此
$$
        \log E_X e^{t T}\le C(k^2+t^2 k^{-2+2b_*})
                        \le C'(1+|t|^{2/(2-b_*)})
$$
末步取 $k\asymp(1+|t|)^{1/(2-b_*)}$。指数严格小于二。由[面二次型分离](plane.md#证明)得 $\operatorname{Var}T>0$。

整函数 $M(z)=E_X e^{zT}$ 若处处无零，可取全纯对数 $h$ 并令 $h(0)=0$。$\Re h$ 在半径 $R$ 圆盘内由 $C(1+R^{2/(2-b_*)})$ 上盖。对圆周 Fourier 二次系数应用此上盖，减去常数上盖后的实部有固定符号且其平均由中心值确定，得到
$$
              |h''(0)|\le C R^{-2}(1+R^{2/(2-b_*)})\to0 .
$$
这与正方差矛盾。有限自由图在非负磁方向的 Lee–Yang 定理使零点全在虚轴。固定规则面窗可按原格面平均趋于迹，再按方差的 Wick 上盖传整函数局部一致极限，或先用非负薄体窗。由 Hurwitz，两开半平面仍无零，故存在实 $u\ne0$ 使 $E_X e^{\mathrm i u T}=0$。这里不需要首根单纯性。

若 $d_f\ne0$，取实 $t$ 满足 $t c_\beta\sqrt\mu\, a_0 d_f=u$。由 (2) 或连续逆变换的指数尾，
$$
                 \int_\mathbb R e^{t y}p(y)\,dy
                          = e^{t^2/2} E_X e^{\mathrm i t A}=0 .
$$
密度积分为一且偶对称，因此必有一段负区间，并有某个偶矩严格负。否则将 $\cosh(t y)$ 逐项积分会得到至少一，任意速指数尾保证绝对收敛。这给 (3)。

## 量词与缺口

若 C 成立，所有联合极限有 $d_f=0$，(2) 与指数尾给 (4) 两个右侧。若 C 失败，由[双格距稿的远磁荷恢复](comparison.md#回到-c)先选两条不同切线，再选一枚固定模板使 $d_f\ne0$。沿同一条实现列可对任意上述小固定 $\mu$ 应用 (3)，故两个右侧都失败。即使 (6) 的小实角度上盖已经使 $\sup_s|\Psi_N(s)|$ 的上极限为一，有号表也仍可能有负区间。尚未证明固定偶矩的渐近非负性，单凭交叉配对中的投影是正算子不足以保证它。
