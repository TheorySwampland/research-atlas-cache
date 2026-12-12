# 截锥模序给出复半平面上的正核

Lacia，ising-c4-07。采用[整锥标准部分与谱律](../orbit/entropy.md)、[长度振荡 (1)–(7)](../metric/front.md)、[无穷总量的单迹列](../conecenter/transport.md#中心与标准部分)、[谱支撑到整列收缩](../conecenter/spectrum.md#先在模型波作虚位移)及各自的候选前提。固定伸缩不变正测度 $0<\int B\,d\pi<\infty$。本页取 $K_*<\infty$，不要求三迹反交换。$\pi_{\rm c}$ 是圆周率。

## 结论

单迹标签按单位向量 $v$ 归一，$Ev=v$。在 $E$ 部分记 $L=D_+-D_{\rm g}$，$\rho(I)=\|\mathbf1_I(L)v\|^2$。取辐角在 $[0,\pi_{\rm c}]$，写
$$
     h(z)=z^{iL}v,\qquad c=64K_*=\int\lambda\,d\rho,\qquad
            \rho(-d\lambda)=e^{-2\pi_{\rm c}\lambda}\rho(d\lambda).
$$
$h$ 在上半平面是全纯收缩，非零实轴上为单位向量。内部参考质量到长度的三半阶变换为 $\mathcal H$，归一迹嵌入为 $J$，$V=J\mathcal H$。$V$ 包含真长度 $\Lambda$ 的零部分，是全等距。参考长度 $r>0$ 上的算子为 $H_2=-\partial_r^2+2/r^2=\mathcal H M^2\mathcal H$。

任取 $N>0$ 与 $\Im z\ge0,\ z\ne0$，设
$$
   A_N(z)=e^{-iNz\Lambda^2}V e^{iNzr^2},\qquad
   T_N(z)f=h(z)\otimes e^{-iH_2/(4Nz)}f.
$$
两份都是闭边界强连续、内部全纯的收缩。第一份的定义先取 $r$ 紧支输入，由长度支撑避免无界乘积，再由上尾积分的收缩界延拓。则在上半平面
$$
  \boxed{\quad
      K_N(z,w)={A_N(z)^*A_N(w)-T_N(z)^*T_N(w)
                           \over -i(w-\bar z)}
                           \ \text{为正定算子核} .
         \quad}                                                      \tag{1}
$$
特别给出一种从真长度到整锥模伸缩的收缩比较。对 $f\in C_c^\infty(0,\infty)$，$D(\xi)=1-\|m(\xi+i)\|^2$ 为[迹损失](../orbit/deficit.md)，$\mathscr F$ 表在 $r$ 作酉对数换元后继以酉 Fourier 变换，频率号负。则有连续的实边界对角值
$$
 \boxed{\begin{aligned}
    \langle f,K_N(t,t)f\rangle
       &=\frac{c}{|t|}\|f\|^2+\frac{\langle f,H_2 f\rangle}{4Nt^2}
         -N\int_{\mathbb R}D(\xi)
              \left|\mathscr F\,[r e^{iNt r^2}f](\xi)\right|^2d\xi
                            &&(t\in\mathbb R\setminus\{0\}),\\
    |z|^2\langle f,K_N(z,z)f\rangle
       &\le \int_{\mathbb R}
            P_z(t)t^2\langle f,K_N(t,t)f\rangle\,dt
                            &&(\Im z>0),
 \end{aligned}}                                                      \tag{2}
$$
$P_z(t)=\Im z/(\pi_{\rm c}|z-t|^2)$。后一式容许右侧无限。[复频率稿](rate.md)将它用于三迹形状。这两式都不要求假设 $E$ 约化真长度。

## 物理模群中的精确换元

使用 $2ab=M^2+k^2$，$b>0$，横向动量 $k$，$Y=i\partial_k$。外测度 $db\,dk/b$，内部在 $dM$ 上。设 $u=\log b,\ \gamma=e^u/2$。嵌入单迹波时先取
$$
   \Psi(b,k,M)= b^{-1}v\,G(u,k/b,M/b).
$$
所以 $G$ 的测度为 $du\,dd\,dr$，$d=k/b,\ r=M/b$。在此表示几何伸缩就是 $u$ 的平移，生成元 $P_u=-i\partial_u$。$R_\infty$ 表整锥图第一块，$R_N$ 表截锥 $\{x\in V_+:x^u<N\}$ 的相应图块，此处 $x^u$ 是时空零坐标。$R_N\le R_\infty$，而 $R_\infty$ 在上述波间的矩阵是把
$$
               R(P_u)=(1+e^{-2\pi_{\rm c}P_u})^{-1}
$$
夹在 $G(u)\mapsto h(\gamma)\otimes G(u)$ 的像上。事实上 $(D_{\rm g}+L)$ 的酉先平移 $u$ 再乘 $e^{itL}$，与 $h(\gamma)^*h(e^t\gamma)$ 的读数相同。这里 $h(\gamma)^*h(\delta)$ 表示向量内积。

按[截锥酉 (5) 后](../metric/front.md#截锥酉的参数平均)，$R_N$ 是将同一 $R(P_u)$ 夹在
$$
          e^{-ib(Y^2+\Lambda^2)/(2N)} e^{-iNa}\Psi
$$
的像上。下面在这个像的外横动量和内部各作一次与 $u$ 无关的酉换元。令 $S=-\partial_d^2+H_2$，最终像恰为
$$
    \text{固定单位相位}\ \cdot
                (1\otimes A_N(\gamma))\,e^{iS/(4N\gamma)}G(u).
       \tag{3}
$$

具体地，横动量取 Fourier 核 $e^{iky}/\sqrt{2\pi_{\rm c}}$，再令 $y=N d'$，乘回 $\sqrt N$。波的横部分得到核
$$
       \sqrt{N\gamma/\pi_{\rm c}}\ e^{-iN\gamma(d-d')^2},
$$
即 $e^{-i\pi_{\rm c}/4} e^{i(-\partial_d^2)/(4N\gamma)}$。内部作共同伸缩 $U_N^{-1}$，其中 $U_N$ 使质量波变为 $\sqrt N f(NM)$，真长度相反。于是在 $V$ 右边出现的核为
$$
       \sqrt{4N\gamma/\pi_{\rm c}}\,
        \left({\sin(2N\gamma rr')\over 2N\gamma rr'}
                             -\cos(2N\gamma rr')\right)e^{-iN\gamma r^2}.
$$
它是 $-e^{-i\pi_{\rm c}/4}e^{iN\gamma r'^2}e^{iH_2/(4N\gamma)}$。可用三维自由群验证。以 $Y_1(\omega)f(r)/r$ 取任一单位一次球谐波，负 Laplace 就是 $H_2$。自由群 $e^{i(-\Delta)/(4N\gamma)}$ 的核为 $(N\gamma/\pi_{\rm c})^{3/2}e^{3i\pi_{\rm c}/4}e^{-iN\gamma|x-x'|^2}$。球面积分的系数为 $4\pi_{\rm c} i\,(\sin l/l-\cos l)/l$，$l=2N\gamma rr'$，再乘 $rr'$ 得到上述相位及核。自由核可先以小正热时间正则化再取二次极限。最后乘伸缩后的 $e^{-iN\gamma\Lambda^2}$ 即得 (3)。这一步保留了[长度振荡 (7)](../metric/front.md#两次去掉二次相位)的有限 $N$ 误差，恰好由自由群给出。

## 从正实轴得到全上半平面

先在 $d,r$ 的乘积空间使用 $S$，两份算子改成 $1\otimes A_N(\gamma)$ 和 $h(\gamma)\otimes e^{-iS/(4N\gamma)}$。在图块比较中取 $G(u)=e^{-iS/(4N\gamma)}F(u)$。于是由 (3)，小图块恰用第一份像，大图块恰用第二份像。按 $du$，$R(P_u)$ 的核为
$$
        \tfrac12\delta(u-u')+
             \frac{i}{4\pi_{\rm c}}\,{\rm pv}
                           \frac{1}{\sinh((u-u')/2)} .
$$
可先对 $R(\xi)$ 求导，用 $R'(\xi)=\pi_{\rm c}/(2\cosh^2(\pi_{\rm c}\xi))$ 和 Beta 积分，再以 $R(\xi)+R(-\xi)=1$ 定出常数。两像逐点等距，所以 $\delta$ 相消，用 $\delta=e^{u'}/2$ 另记第二个正参数，则余下大减小的核正是 (1) 所示形式乘 $\sqrt{\gamma\delta}/(2\pi_{\rm c})$。取 $F$ 为紧支光滑函数乘光滑紧支的内部测试的有限和。两份内积核对 $\gamma,\delta$ 连续可微，第一份由长度支撑，第二份由 $S$ 图和 $\int|\lambda|d\rho<\infty$。因而主值相减后给通常的连续核。若需直接使用上述分布式，可先将第二份的 $L$ 谱截到紧带、在 $u$ 作光滑逼近，截断后的 $\delta$ 差消失于极限，主值分子扣去各自对角，再由导数一致收敛通过。用小窗逼近任意有限组正参数，得正实轴的正定性。

取 $d$ 上范数一且 $-\partial_d^2$ 范数趋零的光滑波，例如扩宽同一枚窗。第一份核不变，第二份在各有限点及对角都去掉横向自由群。故正实轴上得到 (1) 中只含 $H_2$ 的版本。

说明边界正定性为何可延至内部。对 $B=A_N,T_N$，分别置
$$
        K^B(z,w)=
              {I-B(z)^*B(w)\over-i(w-\bar z)}.
$$
这是正定核，因解析收缩在向量 Hardy 空间的乘法为收缩，对 $z\mapsto B(-\bar z)^*$ 作此计算并在 $-\bar z,-\bar w$ 测再生核即可。这里用右线性的内积。若先把 $B$ 定义在稠密的紧支波上，算子范数上盖一给全空间强全纯延拓。这两个核在非零实轴对光滑紧支 $f,g$ 有连续的闭边界配对。异点直接得到。近同一点时，$A_N$ 作用在该波上跨实轴全纯，$T_N$ 的内积由
$$
       \int e^{i(\log w-\overline{\log z})\lambda}d\rho(\lambda)
        \left\langle e^{-iH_2/(4Nz)}f,e^{-iH_2/(4Nw)}g\right\rangle
$$
给出。对正轴用 $\rho$ 的一阶矩，对负轴用反射律，均可在闭带边缘对差变量连续求一次导数。第二因子也只依赖 $1/w-1/\bar z$ 且可连续求一次导数，故可除去 $w-\bar z$。

将 $K^{T_N}+K^{A_N}$ 实现成向量 $\Phi(z)f$ 的 Gram 核。具体按内积完成有限张成空间，$z$ 在内部，$f$ 取光滑紧支波；核连续性给同一空间内的非零实边界向量。内部向量全纯，由与生成向量的内积全纯和局部有界性即得。正实边界向量的张成已经稠密，因为消灭全部这些向量的泛函在每个 $f$ 上给全纯函数，在任一正实开段有连续零边界，由反射唯一性它在内部亦零。两核之差由和支配，故给这个 Hilbert 空间上的有界 Hermitian 型。它在正实边界张成上非负，因而处处非负。差 $K^{T_N}-K^{A_N}$ 正是 (1)。以上也说明为何只需正实轴上的物理模序即可处理异号频率。

## 边界导数与 Poisson 上盖

对实 $t\ne0$，在分子第二变量求导。$h$ 的内积导数给 $ic/|t|$，负侧用 $\int\lambda e^{-2\pi_{\rm c}\lambda}d\rho=-c$。参考自由群给 $i\langle H_2\rangle/(4Nt^2)$。$A_N$ 项除以 $i$ 给
$$
      N\big(\|rf\|^2-\|\Lambda V e^{iNt r^2} f\|^2\big).
$$
由[迹损失的正算子比较](../orbit/deficit.md#正算子比较)或对数长度传递，正是 (2) 第一行最后所减的一项。这个公式本身给正性检验，不需有限 $K_s$ 的算子域扩充。

取 (1) 的全纯 Gram 实现 $\Psi_N(z)f$。由 $K_N\le K^{T_N}$ 按正核，有
$$
   \|\Psi_N(z)f\|^2
        \le {C c\over |z|}\|f\|^2+
                   {\langle f,H_2 f\rangle\over4N|z|^2}.
       \tag{4}
$$
事实上 $1-\|h(z)\|^2\le2c\min(\theta,\pi_{\rm c}-\theta)$，$\theta=\arg z$，由 $e^{-2\theta\lambda}$ 的积分在两端的切线下界得到。除以 $2\Im z$ 即第一项。自由群的平方模衰减用 $1-e^{-a}\le a$。于是 $z(1-i\epsilon z)^{-1}\Psi_N(z)f$ 对每个 $\epsilon>0$ 都是有界全纯向量。用 Poisson 平均和 Jensen 后送 $\epsilon\downarrow0$，单调收敛给 (2) 第二行。

**边界。** $K_*=\infty$ 时不能直接延用这一证明。若 $Ev\ne v$，大图块含有非标准恒等直和项。即使 $Ev=v$，导数给实轴对角有限性还用到了 $\rho$ 的一阶矩。其无穷情形需调换到分布测试。

## 不要求有限损失时的内点版本

仍取 $0<\int B\,d\pi<\infty$。改用
$$
            h(z)=z^{iL}Ev,\qquad e=\|Ev\|^2,\qquad
            \rho(I)=\|\mathbf1_I(L)Ev\|^2 .
$$
即使 $e<1$ 或 $\int|\lambda|d\rho=\infty$，也有
$$
               \boxed{\quad\text{式 (1) 在整个开上半平面成立。}\quad}
                   \tag{5}
$$
不声称有 (2) 的有限实轴导数。给出直接的边界测试证明，亦可取代前面的实轴延拓。

仍取 $K^B$，$B=A_N,T_N$。记 $K^0(z,w)=I/[-i(w-\bar z)]$。有 $0\le K^B\le K^0$，后一个差是正定标量核乘 $B(z)^*B(w)$。对两核之和的 Gram 实现 $\Phi$ 及 $F\in L^2(\mathbb R,dt;L^2(dr))$，有
$$
        \Phi[F]=\lim_{\epsilon\downarrow0}
                       \int\Phi(t+i\epsilon)F(t)\,dt
$$
的强极限。先取紧支测试。用 $2K^0$ 支配差向量的平方范数，而 $K^0$ 的模型向量是 $p\mapsto e^{ip z}f$，$p>0$，频率测度 $dp$。于是上述极限存在，范数至多 $\sqrt{4\pi_{\rm c}}\|F\|_2$，再按稠密性延拓。只用 $t>0$ 上的紧支光滑测试所得的向量，其张成也稠密。确实 $K^0$ 的上述模型向量经一个固定有界算子映成 $\Phi(z)f$。与任一固定向量配对所得关于 $z$ 的函数在上半平面 Hardy 二次类中。若它在正半轴有零分布边值，则全纯函数恒零，可用正频 Fourier 支撑的边界唯一性。

记 $\Pi$ 为 $K^0$ 边界配对除以 $2\pi_{\rm c}$ 后的正交投影，按 $dt$ 的核为
$$
           {1\over2}\delta(t-t')+
                  {i\over2\pi_{\rm c}}{\rm pv}{1\over t'-t}.
$$
在 $K^0-K^B$ 中，边界配对相应为 $B^*\Pi B$，这里 $B$ 是实轴上的逐点算子。只需观察在高度 $\epsilon$ 时有 $B(t+i\epsilon)F(t)\to B(t)F(t)$ 于二次范数，并用 $K^0$ 模型的统一界。这个算法不会把两枚无正则性的边界向量直接和主值核相乘。

现在限制 $t>0$，写 $u=\log(2t)$，酉地从 $dt$ 换为 $du$，即波乘 $\sqrt t$。$\Pi$ 在正轴上的压缩恰是 $I-R(P_u)$，符号由 $2\sqrt{tt'}\sinh((u'-u)/2)=t'-t$ 确定，亦可先在光滑测试上核验主值。于是 $K^{T_N}-K^{A_N}$ 的边界二次型除以 $2\pi_{\rm c}$ 后是
$$
     A_N^*(I-R(P_u))A_N-T_N^*(I-R(P_u))T_N
     =(1-e)I+T_N^*R(P_u)T_N-A_N^*R(P_u)A_N .
$$
右端正是两图块之差，因为非标准部分的整锥第一图块为一。这里先带上横向自由群作 (3) 的精确换元，再取展宽横波，在有界的 $R(P_u)$ 两端按强收敛通过。故此差在所有正半轴边界测试上非负。由 $\Phi[F]$ 的稠密性，得到 (5)。

这也表明，若完全没有单迹标准质量，$h=0$，(5) 本身即退为 $K^0$ 乘 $A_N(z)^*A_N(w)$ 的正性。不能把它在该极端上的成立作为排除这一支的理由。
