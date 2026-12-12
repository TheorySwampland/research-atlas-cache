# 法向高频临界系数的横向局域性

本端 ising-c2-08，Lacia。使用 02 [有限轨道窗 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)、[两种有界代表 (5)–(13)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)，03 [有限中心窗](../../20261211-ising-c4-03-even-channel/segment/window.md)、[法向壳 (2)–(3)](../../20261211-ising-c4-03-even-channel/segment/normal.md)、[对数 Gaussian (2)–(6)](../../20261211-ising-c4-03-even-channel/segment/power.md)，07 [反向零旋转 (3)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)和本端[算子从属 (1)–(2)](../operator.md)的候选前提。这里先在一枚实际切线的长度一对数轨道窗上工作，中心标记保留。只用有限窗内的应力真空波上盖、共同域和实楔通量，不需伸缩不变概率。若单纤维上已有同一套输入也可直接使用。

## 结论

取 $2du\,dv-dy^2$。记 $a,b,-k$ 为 $u,v,y$ 的平移生成元，$B$ 为原点右楔 $W=\{u<0<v\}$ 的推进，$H_f$ 为实剖面 $f$ 的零面模平移荷，复剖面用线性延拓。$N$ 为保持 $v$ 的反向零旋转，
$$
      (u,v,y)\longmapsto (u+t y+t^2 v/2,v,y+t v).
$$
$N$ 与 $a$ 强对易。取 $x$ 为有界紧局域 Poincaré 光滑 Hermitian 右楔测试的真空向量经任意固定宽度的推进 Gaussian 磨光，允许核乘固定实指数及有限复张成。允许取反楔的同类测试。任意固定次 Poincaré 生成元作用后仍是这族的有限和。用同类的 $z$，两端所在楔可独立选取。令
$$
      F_{\delta,x}(f,\phi)=\delta^{-3/4}\phi(\delta a)H_f x,\qquad
           f\in C_c^\infty(\mathbb R),\qquad 0<\delta\downarrow0 .
$$
$\phi$ 先取正半轴内光滑紧支，也允许全轴 Schwartz、$\phi(0)=0$，只读非负频率。则

1. 对任意固定的 $\tau\in\mathbb R$，若 $f,g$ 支撑相距正数，有
   $$
        \boxed{\quad
        \langle F_{\delta,z}(g,\psi),
              e^{i\tau\delta N}F_{\delta,x}(f,\phi)\rangle
                                \longrightarrow0 .
         \quad}                                                       \tag{1}
   $$
2. 固定 $\tau,\phi,\psi,z,x$ 后，沿任意 $\delta\downarrow0$ 的序列存在共同子列，使上述左侧对一切 $f,g$ 收敛到
   $$
        \boxed{\qquad
              \int_{\mathbb R}\overline{g''(y)}f''(y)\,D(y)\,dy ,
              \qquad D\in L^\infty(dy) .
        \qquad}                                                       \tag{2}
   $$
   对 $\tau=0,\phi=\psi,x=z$，$D$ 非负。这里只是临界二次型的系数，未证明其非零，也没有把 $D(y)dy$ 当成每个位置概率本身。

## 只付二阶横向导数

对 $\phi(0)=0$ 记
$$
           L(\phi)=\sup_{s>0}\frac{|\phi(s)|}{\min(s,1)} .
$$
有上盖
$$
 \limsup_{\delta\downarrow0}
      \|F_{\delta,x}(f,\phi)\|
            \le C_x L(\phi)\|f''\|_2 .                              \tag{3}
$$
同一式允许 $f$ 有界、光滑且 $f'$ 紧支。更精确地，右端可把 $L(\phi)$ 换为
$$
       L_2(\phi)=
          \left(\sum_{j\in\mathbb Z}2^{-3j/2}
              \sup_{2^j\le s\le2^{j+1}}|\phi(s)|^2\right)^{1/2}.
$$

说明如何从 03 的估计读取这一点。先在该端[固定楔法向导数](../../20261211-ising-c4-03-even-channel/segment/normal.md#固定楔的法向导数)及[单壳 (2)](../../20261211-ising-c4-03-even-channel/segment/power.md#带推进乘子的单壳估计)中保留各项。$l$ 是法向窗的尺度。把该式的 $C_x C_h p^2 l^{-1/4}$ 换为
$$
          C_x C_h\big(l^{-1/4}\|f''\|_2+
                               \|f'\|_2+\|f\|_\infty\big).
$$
确实在小壳中，原函数乘 $T_{yy}$ 的真空波只付 $\|f''\|_2$。粗窗付 $\|f'\|_2$，在 $l$ 有固定正下界时按 $b$ 域直接估计。允许 $f'$ 紧支的扩张由 02 [有界原函数](../../20261211-ising-c4-02-entropy/audit/mixed.md#有界原函数)的截断得到，也可在 (3) 的估计前逐一将 $f$ 乘 $\chi(y/R)$，其一、二阶导数在 $L^2$ 收敛。反楔由楔反射处理。乘固定指数的 Gaussian 只改变中心和前常数。

按 03 的双 Gaussian 分离，分别对壳权 $l^{-1/4}$ 和常数项求和，皆收敛。其 (5) 后用 $b a x$ 去掉内平移，未投影 $b$ 前即有
$$
    \|\mathbf1_{T\le a\le2T}H_f x\|
       \le C_x\left(T^{-3/4}\|f''\|_2+
                T^{-1}(\|f'\|_2+\|f\|_\infty)\right),\qquad T\ge1 . \tag{4}
$$
取法向窗参数为 $c/T$，使 Gaussian 的 Fourier 变换在这带离零。对 $a\ge1$ 按 $\delta a\asymp 2^j$ 求平方和。第二项只给 $O_{f,x}(\delta^{1/4}\sqrt{1+|\log\delta|})L(\phi)$，$a<1$ 也趋零，得 (3)。同一估计对 $b^j F_{\delta,x}$ 使用 $b^j x$ 即可。

## 小尺度的局部流

先取紧支 Gevrey 窗 $\lambda$，阶数严格在一与二之间，$\int\lambda=0$，可复值。记 $\widehat\lambda(s)=\int e^{isu}\lambda(u)\,du$，$\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$。取实光滑 $\zeta$ 在 $[-1,1]$ 为一，支于 $[-2,2]$。对任一固定 $d>0$ 令
$$
       L=d/\delta,\qquad
       A_\delta(f,\lambda)=
          \int\lambda_\delta(u)\zeta(v/L) f(y)
                                   T_{vv}(u,v,y)\,du\,dv\,dy .
$$
则
$$
     \|A_\delta(f,\lambda)x
             -\widehat\lambda(\delta a) H_f x\|=O_{x,f,\lambda,d}(\delta).
                                                                    \tag{5}
$$
这里使用原点推进磨光的 $x$，以下补明如何从扩楔的估计返回原点。先对以 $W(C\delta,-C\delta)$ 为楔的推进磨光 $x_\delta$ 用 02 [双代表 (12)–(13)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)。取 $C$ 大于法向窗支撑半径再留固定余量。其 $F$ 估计给出 (5) 中局部流与
$$
             \int \lambda_\delta(u)e^{iua}H_f e^{-iua}\,du
$$
作用于 $x_\delta$ 的差为 $O(\delta)$。该估计对实虚部分别使用，法向窗无需正或归一，真空尾只用其固定阶 Fourier 上盖，图恢复用相同的 Gevrey 界。有限中心窗的前提如 03 [定量分割 (2)–(4)](../../20261211-ising-c4-03-even-channel/segment/window.md#定量分割)。在 $v$ 远端估计中只须 $|T_{vv}|\lesssim b^2$，$a=(M^2+k^2)/(2b)$ 和有限窗的 $dM$ 上盖，故 $L=d/\delta$ 给 $O_d(\delta)$。反楔独立选相反扩楔。

扩楔推进和原推进在积分参数 $r$ 下只差平移 $\delta V(r)$，$V(r)$ 受 $C(1+e^{|r|})$ 控制，其两分量是固定实指数的有限和。对平移作任意固定阶 Taylor 展开，通过 Gaussian 积分可将 $x$ 写为 $x_\delta$ 加若干 $\delta^j x_{\delta,j}$、$j\ge1$ 及余项，$x_{\delta,j}$ 是同一扩楔的同类测试。余项在任一预定平移图内为 $O(\delta^n)$，$n$ 可任意预选。展开时把平移导数送回原测试，只多固定指数因子。局部流的能量图代价按[应力 (1)](../operator.md#结论)至多固定逆幂，取 $n$ 大于此幂再加二。其余各项分别用扩楔估计转回。同一办法对 $N$ 或普通平移作用后的 $x$ 适用。最后用 $\|H_f w\|\le\|f\|_\infty\|b w\|$ 去内平移，代价 $O(\delta)$。这就证明 (5)。

## 分离剖面与正频

现在另取一枚窗 $\omega$，记 $C_\delta=A_\delta(g,\omega),\ A_\delta=A_\delta(f,\lambda)$，$U=e^{i\tau\delta N}$。若 $f,g$ 支撑相距正数，则 $d$ 取得足够小后，$C_\delta$ 和 $U A_\delta U^*$ 的支撑类空。确实横向改变量至多 $2|\tau|d$，法向 $u$ 仍在固定倍的 $\delta$ 内，$2|\Delta u\,\Delta v|$ 至多 $C_{\lambda,\omega,f,g,\tau}d$，这里 $d\le1$。故在共同光滑域上
$$
        \langle C_\delta z,U A_\delta x\rangle
                    =\langle U A_\delta^* U^* z,C_\delta^* U x\rangle .
                                                                    \tag{6}
$$
两端强微分和实时间应力从属给这一步，也可将紧窗分成小菱形片。按 $N$ 作任意足够高阶的 Taylor 展开，$U^* z$ 和 $U x$ 在右边分别可换成 $z,x$，每个向量经局部流后的误差为 $O(\delta)$。理由同 (5) 的末段，$N$ 的各次微分是同类测试，余项用平移能量图的固定逆幂上盖及群协变控制。

将 (6) 除以 $\delta^{3/2}$ 并用 (5)，各次换元的误差为 $o(1)$，因为各主向量范数为 $O(\delta^{3/4})$。右侧两窗读取 $\overline{\widehat\lambda(-s)}$ 与 $\overline{\widehat\omega(-s)}$，$s\ge0$。先固定 $\phi,\psi\in C_c^\infty(0,\infty)$，取它们的逆 Fourier 窗，在 Schwartz 拓扑内用上述 Gevrey 紧窗逼近，保持积分零。可先紧截断，再与紧支 Gevrey 近似单位卷积，最后减去小倍数的单位积分窗。故正频逼近且负频在 (3) 中消失。每次取定近似后可独立选 $d$，最终的谱配对不含 $d$。先送 $\delta\downarrow0$ 再去近似，得 (1)。一般 $\phi,\psi$ 用正半轴内截断在 $L_2$ 的意义下逼近即可。

## 二阶导数上的乘法算子

由 (3) 及可分性可选共同子列使配对收敛，极限是 $g'',f''$ 上的有界型。紧支光滑函数的二阶导数在 $L^2(\mathbb R)$ 稠密，因为正交补只能是平方可积的仿射函数。令 $T$ 为对应有界算子。(1) 直接说明具有分离支撑的**原测试**之间配对为零。为把它用在导数之间，固定 $c\in\mathbb R$，任取 $u\in C_c^\infty(-\infty,c),\ v\in C_c^\infty(c,\infty)$。给 $u$ 从右取两次原函数，$v$ 从左取两次原函数。所得两函数在靠近 $c$ 的一侧都为零，远离 $c$ 的一侧至多呈仿射增长。在距离 $R$ 至 $2R$ 的各自远端光滑截断，二阶导数的 $L^2$ 误差至多 $O(R^{-1/2})$。各次截断的原测试仍分离，所以 $\langle v,Tu\rangle=\langle u,Tv\rangle=0$。这给 $T$ 与全部半轴投影对易，因而为 $L^\infty$ 乘法算子，证 (2)。
