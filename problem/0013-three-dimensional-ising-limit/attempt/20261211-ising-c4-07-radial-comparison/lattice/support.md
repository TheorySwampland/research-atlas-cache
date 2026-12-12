# 半侧模包含、楔的真空支撑和远楔

ising-07，Lacia。条件结论。固定一枚实际切线，采用[全轴公共空间](internal.md#两根零旋转的交换子部分)、[异轴 (1)](axis.md)、[法向图和低能 (5)](parabola.md)的记号。新增使用 08 [代数的半侧包含 (2)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#代数的半侧包含)、02 [二阶矩识别](../../20261211-ising-c4-02-entropy/review/orbit.md)、t16x [楔对偶](../../20261211-ising-kac-fold/modular/wedge.md)的逐切线版本。关键是所用 $Q_n$ 确为搬运楔代数到截锥的模平移，不能只以光线位置二阶矩的下界代替。沿一列切线时，以下逐张的半侧公式、低能上盖和前述公共空间的群协变都须成立。

## 结论

在完整 Hilbert 超积上，对逐列给出的代数 $M=(M_j)$ 定义
$$
    s(M)=\operatorname{proj}
          \overline{\{[A_j\Omega_j]: A_j\in M_j,\quad
                                     \sup_j\|A_j\|<\infty\}} .
$$
这是闭张成投影。与真空向量在 $M$ 本身的支撑有方向差别，它用的是 $M$ **作用**在真空上的像。令 $\mathcal T$ 为[内部群实现 (7)](internal.md)中的全方向抛物线谱紧公共空间。则有正交分解
$$
          \mathcal T=\mathcal T_1\oplus\mathcal T_0,\qquad
          s(M)|_{\mathcal T}=\operatorname{proj}_{\mathcal T_1}       \tag{1}
$$
对下列每个 $M$ 都成立。

* 任一楔及其对楔，任意固定位置和方向。
* 任一这样的楔中的未来或过去抛物截锥，及截锥代数的交换子代数。

两个空间都约化 $\mathfrak B|_{\mathcal T}$ 和物理 Poincaré 群。具体地，第一部分的每枚向量、每份精度、每个上述区域均容许一致有界的原网算子列在真空上逼近。界可随精度和区域而变。第二部分的向量在任一上述区域的**整个单位球**上，单腿真空矩阵元均一致趋零。

对单位向量 $\xi=[\xi_j]\in\mathcal T_1$ 取单位代表。给定 $W=\{u<0<v\}$，沿通常对称空间轴向外推开其对楔距离 $\ell$，记所得远对楔为 $W'_\ell$，则
$$
 \boxed{\qquad
   \lim_{\ell\to\infty}\lim_{\mathcal U}
       \|\omega_{\xi_j}-\omega_{\Omega_j}\|_{\mathcal M_j(W'_\ell)_*}
                  =0 .
       \qquad}                                                       \tag{2}
$$
任意固定楔标架同样成立，且可在紧族标架上一致。这里比较的是完整远楔的态，测试算子允许依赖 $j$ 及 $\ell$。在每张原网上写 $\omega_w(A)=\langle w,Aw\rangle$。尚未把 (2) 推到完整外部，也未排除 $\mathcal T_0$。

## 模群紧性下的两份支撑

设每张网的 $\Omega_j$ 对 $M_j$ 循环分离。记 $R_M$ 投到模群 $\Delta_{M_j}^{it}$ 有原列一致连续模的向量，定义与[异轴稿](axis.md)中 $R_n$ 一样，但在完整超积中取。则
$$
   \boxed{\qquad
       s(M) R_M=s(M') R_M,\qquad
       [s(M),R_M]=[s(M'),R_M]=0 .
         \qquad}                                                      \tag{3}
$$
事实上按逐列模群作 Gaussian 卷积 $S_\delta$，在 $R_M$ 上强趋恒等，在其正交补上为零。核的一次范数给像的连续模。$S_\delta$ 对 $s(M),s(M')$ 的像都保持，因为模共轭保持相应单位球。$S_\delta$ 自伴，故对易，强极限亦然。对 $A_j\in M_j$ 一致有界，$S_\delta[A_j\Omega_j]$ 仍用这一代数的磨光元表示，并可写成 $[B_j\Omega_j]$，$B_j\in M'_j$ 一致有界。具体令 $A^{(\delta)}_j$ 是按模自同构的磨光，在模参数 $\pm i/2$ 处范数至多为原上盖乘平移到该虚度的 Gaussian 的一次范数。Tomita 式
$$
      A^{(\delta)}_j\Omega_j
            =J_j\Delta_{M_j}^{1/2}(A^{(\delta)}_j)^*\Omega_j
$$
给所需交换子元。交换两代数同理。先在固定 $\delta$ 取闭包再撤掉磨光，得到 (3)。这里只用逐列卷积，不把超积中的固定实群元直接积分。

若 $N_j\subset M_j$，则 $s(N)\le s(M),\ s(M')\le s(N')$。对任一 $\xi\in R_N\mathcal H^{\mathcal U}\cap R_M\mathcal H^{\mathcal U}$，由 (3) 反向夹取得两份投影的期望相等。投影有序，故
$$
                            s(N)\xi=s(M)\xi .                       \tag{4}
$$
不需要其中一份模群约化另一份支撑。

## 应用于楔与截锥

楔模群是物理推进。原点标架中取
$$
 W=\{u<0<v\},\qquad
 C_{n,c}=\{-1/(2c)<u<0,\ v>c y^2/(1+2cu)\}.
$$
截锥代数和模群分别由
$$
     \mathcal M(C_{n,c})=V_c\,\mathcal M(W)\,V_c^*,
 \qquad V_c=e^{icQ_n},\qquad
     V_c e^{isB} V_c^*=e^{ic(1-e^s)Q_n} e^{isB}                     \tag{5}
$$
给出，$B$ 为推进生成元。$\xi\in\mathcal T$ 有原列推进连续模和 $Q_n$ 谱紧性，故在这两份模群的连续部分。平移和换轴后仍是如此。由 (3)、(4) 可把楔换成对楔、截锥代数换成其交换子代数，且随意在含有该截锥的楔间换用 (4)。

说明全部楔连通的细节。平移某一楔前后，总有同向更大的楔同时包含两者。改变楔的过原点棱，可先固定一条未来光线 $n$，只改变对向零轴。新楔与 $W$ 共享 $u<0$，另一面可写成 $v+\alpha y+\alpha^2 u/2>d$，其中 $\alpha$ 为固定实数。取 $c=1$ 的截锥向正 $v$ 方向平移充分大的固定量。因其 $u$ 有界且 $v$ 从下盖住 $y^2$ 加平移量，它同时包含于两楔。改变另一条轴时可先转到对楔。未来光线的不同有序对只需有限次改变其中一条即可相连。由 (4) 即知所有这些投影在 $\mathcal T$ 上的作用相等。过去截锥也可用反向标架和楔模共轭得到。

还须验证公共投影的像仍在 $\mathcal T$。固定一楔记 $s=s(\mathcal M(W))$。先用 $g_j\to1$ 的任意一列 Poincaré 小变换，其中趋近可按超滤子理解。上一段对两轴同时缓慢改变的楔仍成立。具体可先改变其中一轴再改变另一轴，变动角度均在紧坐标片内，两条光线保持正角距。所需截锥平移量可取共同上界。这些变动标架下，$\xi$ 的两类模连续模依旧成立，因为搬回的原列向量只差趋零量或固定标架换元。故
$$
          [U_j(g_j)]s\xi=s(\mathcal M(g_j W))\xi=s\xi .
$$
这里首个等号用 $[U_j(g_j)]\xi=\xi$，并把平移也合在 $U_j$ 内。故 $s\xi$ 有原列 Lorentz 一致连续模及平移一致连续模。后者使 $s\xi$ 能量紧，按时间一参数群窄 Gaussian 卷积即可，因其频率乘子在无穷远消失。再固定任意一轴，换到相应楔取 $s$。对 $c_j\downarrow0$，$\mathcal M(C_{n,c_j})$ 夹在固定截锥代数与楔代数之间，故
$$
               [e^{ic_j Q_{j,n}}]s\xi=s(\mathcal M(C_{n,c_j}))\xi=s\xi .
$$
负参数由酉性得出。即 $s\xi$ 也有该轴的 $Q$ 谱紧性，故属于 $\mathcal T$。以任意趋零参数列检验一致连续模与取邻域上确界等价，若上确界不趋零可逐项选取接近上确界的参数。上述论证给公共投影约化 $\mathcal T$。群协变使其在 $\mathcal T$ 上与物理群交换。任一给定支撑的有界局域列可选包含支撑的楔，其代数与伴随保持相应 $s$ 的像。限制至保持 $\mathcal L$ 的列，再用 $\mathcal T$ 约化 $\mathfrak B$，得 (1)。

## 远对楔上盖

在任一原网令 $z\in V(C_{n,c}),w\in V(W'_\ell)$，这里 $V$ 取相应代数的自伴真空向量实闭包。记 $p_\Omega$ 为真空投影。则
$$
     |\langle z,(1-p_\Omega)w\rangle|
             \le C(1+c\ell)^{-1/4}\|z\|\,\|w\|.                    \tag{6}
$$
取 $z=V_c z_0$，$w=\tau_{-\ell e_x}w_0$，其中 $z_0\in V(W),w_0\in V(W')$。两向量在各自模群的四分之一圈都有范数至多原范数的延拓，因为半圈范数由模共轭保持。物理推进 $e^{isB}$ 在 $s=i\pi/2$ 把 $V_c$ 变成 $e^{-cQ_n}$，在 $s=-i\pi/2$ 把 $\tau_{-\ell e_x}$ 变成 $e^{-\ell D}$。前式来自 (5) 的齐次性，后式由 $-\ell e_x$ 的虚推进成为 $i\ell e_0$。在所用开带，前一乘子的参数虚部非负，后一位移的虚部为未来类时，故均为收缩，在实轴有连续边值。可先配紧推进谱测试，用有界带解析唯一性得到
$$
    \langle z,(1-p_\Omega)w\rangle
       =\langle e^{-cQ_n}e^{-\pi B/2}z_0,\,
                    (1-p_\Omega)e^{-\ell D}e^{\pi B/2} w_0\rangle .
$$
依[低能 (5)](parabola.md#低能投影)，
$$
       \|e^{-\ell D}(1-p_\Omega)e^{-cQ_n}\|
       \le C\int_0^\infty\!\!\int_0^\infty
                 e^{-r-t}\left(\frac{rt}{\ell c}\right)^{1/4}dr\,dt .
$$
这是两个正指数乘子的谱层积分，无须两者对易。再与平凡界取小得 (6)。

最后在 (1) 的第一部分取 $\xi$。给定 $\epsilon>0$，取任意固定 $c>0$，按定义有 $A_j\in\mathcal M_j(C_{n,c})$、$\|A_j\|\le K_\epsilon$ 使 $\lim_{\mathcal U}\|A_j\Omega_j-\xi_j\|\le\epsilon$。对任意远对楔中自伴收缩 $F_j$，局域性给
$$
             \omega_{A_j\Omega_j}(F_j)
                  =\langle A_j^* A_j\Omega_j,F_j\Omega_j\rangle .
$$
右边由 (6) 与 $\|A_j\Omega_j\|^2\omega_{\Omega_j}(F_j)$ 至多相差 $C K_\epsilon^2(1+c\ell)^{-1/4}$，其余替换代价 $O(\epsilon+\epsilon^2)$。先送 $\ell$ 再送 $\epsilon$ 即得 (2)。紧族的版本可将标架搬回固定楔，按原列群连续模用有限网代替。

**边界。** (6) 比较一枚固定截锥与向外平移的对楔，不能直接处理固定类空间隔下两枚截锥的弱零配对。单个远楔的范数差趋零也没有控制不同远楔中任意长的混合乘积。
