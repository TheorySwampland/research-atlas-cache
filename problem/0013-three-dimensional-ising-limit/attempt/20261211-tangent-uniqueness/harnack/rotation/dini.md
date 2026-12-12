# 热源一次时间积分下的全重数调和性

Lacia，t16v。候选推导。取[位移差端点](endpoint.md)的双楔测试、角宽、共同图核及所列的上游，只以局部弱极限代替位移差上盖。采用本端[源热流的一次积分 (2)、(4)][source]及 t16y [零质量初值][rest]的记号和候选输入。下面的证明不负责磁零点标定，也不从局部读数推出全体实际切线的统一积分上盖。

## 假设

沿用[端点稿](endpoint.md)的 $Y=Y_j,\ R=r^2\to\infty,\ X_j=Y_{[1/r]}\to X$ 及 $s,\epsilon,G,Z_s,H_h$。定义
$$
       W_j(q)=J_Y(R)m_Y(Rq)=m_{X_j}(r,rq)
                                      \qquad(Rq\ge3).
$$
假设
$$
 \boxed{\qquad
       \lim_{\epsilon_0\downarrow0}\limsup_j
          \int_{3/R}^{\epsilon_0}\sqrt{W_j(q)}
                                     \frac{dq}{\sqrt q}=0 .
       \qquad}                                                      \tag{1}
$$
由 [热流史 (4)][source]，这正是其 (2) 的热源 Dini 条件。

还用两份局部输入，在固定 $X$ 时参看 07 [Green 密度 (2)–(4)][deficit] 及本端[局部热流入口][local]。以下明确写出所需形式，允许在其各自验证的范围内调用。

* 在任意 $sP_Y$ 正紧窗上，$H_\epsilon(sP_Y Z_s/G)$ 按 10 [动量入口][inlet] 的物理识别弱趋
$$
                Z'(b,k)=e^{-b-k^2/(2b)}b^{1/2}V(b),\qquad
                      V(b)=e^{-b\Lambda^2/2} C .
$$
    此处平滑窗在极限中为对应的 $b$ 乘子。$C$ 是正长度有限截断上的相容向量。下文只需对共同双楔测试成立。
* 对几乎每个 $q>0$，有 $2\pi\|V(q)\|^2\le\liminf_j W_j(q)$。若先抽取非增函数的局部极限，只在其连续点需要这个下盖。

则在 $\mathcal K_1=\operatorname{Dom}(1+\Lambda)$ 的反对偶中
$$
 \boxed{\qquad
              (1+\Lambda)^{-1} C\in\mathcal K,\qquad
              \cos(vM)C=C\qquad(v\in\mathbb R).
           \qquad}                                                  \tag{2}
$$
$\mathcal K$ 为极限切线的整个内部空间。无需对所有 $j$ 假设 $sA_Y[Z_s/G]$ 有界。第二项允许再取偶 Schwartz 质量窗 $f$，给 $f(M)C=f(0)C$。

## 端点长度图及测试

由 (1) 和非增性，略去有限多项后，
$$
       W_j(q)\le C\max(1,q^{-1})\quad(q\ge 6/R),\qquad
       \sup_j\int_{3/R}^1\sqrt{W_j(q)}\,\frac{dq}{\sqrt q}<\infty .
$$
在小端用 $[q/2,q]$ 的积分，较大 $q$ 用单调性。按 Fatou 得 $\int_0^1\|V(q)\|dq/\sqrt q<\infty$。在 $C$ 的任意长度紧截断上用
$\int_0^1 e^{-q\lambda^2/2}dq/\sqrt q\asymp (1+\lambda)^{-1}$ 和三角不等式，再穷尽截断，得 (2) 首项。

双楔测试记作 $\phi=(ab)^N\psi$，$\psi$ 可取右楔内紧局域群光滑元产生的 $z$ 或其推进 Gaussian 平均。与[端点稿](endpoint.md)相同，$N$ 可取得充分大。这里在 $k=0$ 取 $\mathcal K_1$ 值的迹。确实
$$
       \partial_k\phi=a(ab)^{N-1}(b\partial_k\psi)
                          +Nk(ab)^{N-1}\psi .
$$
$b\partial_k$ 是保持第一根零轴的零旋转导数。故 $\phi,\partial_k\phi$ 都可用 [t16y 初值稿 (4) 前][initial] 的长度一阶图上盖，对任何固定动量多项式亦然。得到
$$
         \int_0^\infty
             \|\phi(x,\cdot)\|_{H^1(\mathbb R_k;\mathcal K_1)}
                                               \,\frac{dx}{x}<\infty .
                                                                    \tag{3}
$$
这里 $x$ 表光动量 $b$。在零附近先提出 $x^{N-1}$，再用其余动量多项式对 $dx$ 的平方积分和 Cauchy，不要求额外的最低正质量。故 $k$ 的取值连续到 $\mathcal K_1$，且 (3) 支配稍后的极限积分。

## 中间推进的逐档积分

按[端点稿 (4)–(7)](endpoint.md)，仍有 $I_r(r^\kappa)=o(1)$，在 $r^\kappa\le h\le\rho/\epsilon$ 令 $v=h/r$，$\ell\gtrsim 1/h$ 为水平动量模的非中心档。把该稿 (6) 右侧改为未使用逐点历史的
$$
                   C(v\ell)^{-1/4}\sqrt{W_j(c v\ell)}
$$
即可。这里 $c>0$ 固定，$R v\ell\gtrsim r$。按该稿 (5) 的共旋角宽，位置项和能量项除以 $G$ 后合计至多
$$
       C_N \min(1,\ell^{N-1})
            \left(v^{1/2}\ell^{-1/2}
                          +v^{3/4}\ell^{-1/4}\right)
                                      \sqrt{W_j(c v\ell)} .         \tag{4}
$$
在 $0<q=c v\ell\le1$ 用 $dv/v=dq/q$ 积分，由 $v\le1$ 得费用至多
$$
   C_N\min(1,\ell^{N-1})(\ell^{-1}+\ell^{-3/4})
          \int_{3/R}^{\min(1,C\rho\ell)}
                        \sqrt{W_j(q)}\,\frac{dq}{\sqrt q}.
$$
系数逐档可和，对每个固定 $\ell$ 在先取列上极限再送 $\rho\downarrow0$ 后趋零。$q>1$ 用 $W_j\le C$ 直接对 (4) 求和及积分，至多付 $C_N\sqrt\rho$。其余中心片和源项仍沿用端点稿。于是
$$
             \lim_{\rho\downarrow0}
                    \limsup_j |I_r(\rho/\epsilon)|=0 .             \tag{5}
$$

固定 $\rho$ 时只需用 $sP_Y$ 正紧窗的弱极限。具体按 [t16y 初值稿 (8)][initial] 的**第一轴**档 $|P_Y|\asymp rh\ell$，在 $h=\rho/\epsilon$ 有 $v\asymp\rho$。删去 $|sP_Y|\lesssim d$ 或 $|sP_Y|\gtrsim D$ 时，非中心各片的未截断配对上盖为
$$
             C_N\min(1,\ell^N)(v\ell)^{-1/4}
                              \max(1,(v\ell)^{-1/2}).
$$
只在 $\ell\lesssim d/\rho$ 及 $\ell\gtrsim D/\rho$ 求和，故误差在固定 $\rho$ 时随 $d\downarrow0,D\uparrow\infty$ 一致消失。中心片仍由 $h^{-N}/G$ 上盖。负的 $sP_Y$ 离零带只付 $G^{-1}e^{-c_d/s}\|U^+\|$，原单位的 $\|U^+\|$ 一致有界。故依局部假设可除以 $sP_Y$，按初值稿 (9) 后的计算，
$$
    \lim_j I_r(\rho/\epsilon)
       =\int e^{-\rho x-y^2/2}
           \langle\phi(x,\sqrt{\rho x}\,y),
                         e^{-\rho x\Lambda^2/2}C\rangle
                                            \,\frac{dx}{x}\,dy .
$$
由 (3) 支配及 (5)，送 $\rho\downarrow0$。撤掉推进 Gaussian 不改变 $dx/x$，故对每个 $z$ 有
$$
               \int\langle[(ab)^N z](x,0),C\rangle
                                      \,\frac{dx}{x}=0 .           \tag{6}
$$

## 传到整个内部空间

由 [t16y 全重数稿 (3)][rest] 的两个单向平移及半轴唯一性，(6) 给
$$
       \int g(x)
          \langle M^{2N} f(M^2/(2x))z(x,0),C\rangle
                                     \,\frac{dx}{x}=0               \tag{7}
$$
对 $g\in C_c^\infty(0,\infty)$ 和 Schwartz 窗 $f$ 成立。长度图改到一次时，余弦传播的上盖为 $C(1+|v|)$，仍可按 Schwartz 半范数使用。对群光滑测试的取迹用 (3)。可先取共同充分大的 $N$，因为初值稿中的低动量幂损失和推进幂损失只由几何和固定阶局域元范数决定。固定高阶平移导数只改变前置常数。

为在 (7) 用图稠密性，不能在 $\operatorname{Dom}\sqrt{b(1-\partial_k^2+\Lambda^2)}$ 上直接取 $\mathcal K_1$ 值迹。先将 $z$ 按保持第一根零轴的参数 $l$ 零旋转。该旋转保持 $u$ 坐标，任一紧参数段旋转后的紧支仍在 $u<0$。再平移一份足够大的正 $v$ 即回到右楔，所得光滑元可在 (7) 测试。附加相位 $e^{ivx}$ 可改 $g$ 吸收。因此在 (7) 中可用 $z(x,lx)$ 代替 $z(x,0)$，选取相应的旋转号即可。对 $l$ 用任意紧支光滑权平均，左侧在上述共同图上连续，因为 $x$ 限在正紧带且只需 $k$ 的平方积分长度图。于是可按[双楔图核 (1)][core]及全重数稿末节将 $z$ 换成 $g_1(x)g_2(k)w$，$w\in\mathcal K_1$。选 $g_1,g_2$ 在需要的紧支上为一，$l$ 权积分为一。由 $g$ 任意，取 $x=1/2$ 得
$$
                \langle M^{2N} f(M^2)w,C\rangle=0 .
$$
因此 $\langle\cos(vM)w,C\rangle$ 的 Fourier 支撑只在零点。它为多项式，至多一次增长且为偶函数，故为常数。证明 (2)。

**边界。** 极限式只在有上述局部入口的情形使用。特别是变化起点时，两侧紧带上的弱极限及测试识别仍需独立输入。本页未将 Dini 可积替换为逐尺度的 $O(q^{-1})$ 上盖。已局部核对 (4) 的几何和、(3) 的导数和用旋转消掉取迹费用的次序，未复核全部上游。

[source]: ../../shell/stationary/source-history.md#径向密度的同一条件
[local]: ../../shell/stationary/source-dini.md
[deficit]: ../../../20261211-ising-c4-07-radial-comparison/ground/deficit.md
[rest]: ../../../20261211-scale-rigidity/sphere/rest.md
[initial]: ../../../20261211-scale-rigidity/sphere/initial.md
[inlet]: ../../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[core]: ../../shell/ground/core.md
