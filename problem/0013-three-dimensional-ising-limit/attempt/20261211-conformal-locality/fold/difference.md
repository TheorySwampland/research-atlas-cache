# 二点函数的格点差分

本页只用[轴向及面对角反射][rp]和 $|x|_\infty\asymp R$ 时 $G(x)\lesssim q_R$ 的固定倍程比较。写 $\tau_v$ 为格点平移，$\nabla_v=\tau_v-1$。对每个整数 $k\ge0$，任一坐标向量 $e$，有
$$
                   |\nabla_e^k G(x)|\le C_k R^{-k}q_R
                           \qquad (|x|_\infty\asymp R,\ R\ge1).
                                                                    \tag{1}
$$

先取 $v$ 为带符号坐标向量或两个不同带符号坐标向量之和，且 $x\cdot v\ge cR$。令 $x=nv+z$，$0\le v\cdot z<|v|^2$。站镜 $v\cdot y=0$ 的正半空间反射内积上，平移 $v$ 诱导正自伴压缩 $T$。对称性来自平移与反射，正性来自 $v\cdot y=-|v|^2/2$ 的镜面。对角方向的后者仍为站镜，轴向用键镜。压缩性可由 $\|TF\|^2\le\|F\|\|T^2 F\|$ 迭代和柱函数的有界性得到，故算子也在商空间上良定。这给
$$
 \nabla_v^k G(x)=\langle \sigma_0,T^n(T-1)^k\sigma_z\rangle .
$$
取 $m=\lfloor n/4\rfloor$，在两边向量各保留 $T^m$。两向量的范数平方均为点与其镜像的二点，距离 $\asymp R$。中间算子由 $\sup_{0\le t\le1}t^{n-2m}(1-t)^k\le C_k R^{-k}$ 上盖。小 $n$ 单独调整常数。这证明所给方向的估计，包括在 $x$ 附近作任意固定格数偏移。

要得到任意 $k$ 阶混合差分，选 $|x_i|$ 最大的一轴，$v_0=\operatorname{sgn}(x_i)e_i$。对 $j\ne i$ 取 $v_j=v_0\pm e_j$ 使 $x\cdot v_j\ge R$（取 $R=|x|_\infty$）。这是一组格基。为了避免把各方向的纯差分界直接当作混合差分界，先取 $k\ge1$，在一个半径 $cR$ 的小盒内令 $u(y)=\psi((y-x)/R)G(y)$，$\psi$ 光滑紧支于这只缩放盒，且中心附近恒为一。上述三方向在全盒仍各有 $y\cdot v\gtrsim R$。差分乘积公式给
$$
 \|u\|_{\ell^1}\lesssim R^3 q_R,\qquad
 \|\nabla_v^{k+4}u\|_{\ell^1}\lesssim_k R^{3-k-4}q_R .
$$
在基本动量盒中，$\max_v|e^{ip\cdot v}-1|\gtrsim |p|$，由格基性在原点附近及其紧补集上分别成立。故
$$
 |\widehat u(p)|\lesssim_k R^3q_R(1+R|p|)^{-k-4}.
$$
乘任意 $k$ 个单位步差分乘子并作 Fourier 反演即得 (1) 及混合版本。若 $R$ 太小而截断影响所需格点，只需增大依赖 $k$ 的常数。

特别地，记 $f(n)=G(n,z)$，$|z|_\infty\asymp R$，$|n|\le CR$。$f$ 偶，故 $|f(1)-f(0)|=\frac12|\nabla_{e_1}^2G(-1,z)|$，进而 $|f(k+1)-f(k)|\lesssim(1+k)q_R/R^2$ 对 $k\ge0$ 成立。对正整数 $a,b\le CR$，求和给
$$
              0\le f(|a-b|)-f(a+b)\lesssim ab\,q_R/R^2.
$$
若 $|z|_\infty$ 小而 $|a-b|\asymp R$，直接用 (1) 的一阶版本乘 $2\min(a,b)$。正号来自[同异号折叠](vector.md)的差自旋相关。

[rp]: ../../20261211-critical-magnetic-path/paper/scale.tex
