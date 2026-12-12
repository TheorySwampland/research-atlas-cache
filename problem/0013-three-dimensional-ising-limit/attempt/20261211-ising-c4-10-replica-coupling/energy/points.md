# 有限正源的着色点表和共同的删点后验

采用[共同着色](color.md)及 t13s [远端 (3)](../../20261211-tangent-uniqueness/transport/charge.md)的候选输入。这里直接用有限张光滑非负体窗，点表保留每次出现的窗标签。因而不需假设某个连续 FK 分划存在。面窗版可用[单面远端 (2)](../plane/charge.md)。本稿的一个用途是同看两份独立层。沿递增读数的梯度选中一枚根分量内的点后，去掉此点，剩下的**所有标签及层号**有同一背景律。切换被标层时，电流和着色的影响仍待比较。

## 有限标签的分划

取一枚实际切线 $X$，$f_1,\dots,f_k$ 为非负非零光滑紧支窗。允许场乘固定正常数，远端泛函相应除以该常数。记
$$
  m_i=\int f_i,\quad M(f)=E e^{X(f)},\quad
  \Gamma(f)=\mathcal L_X(e^{X(f)})=M(f)L(f).
$$
对任意有限槽表 $D$，槽 $j$ 有标签 $i(j)\in\{1,\ldots,k\}$。同一标签可反复出现。对 $A\subset D$，写
$$
        M_A=E\prod_{j\in A}X(f_{i(j)}),\qquad
        \Gamma_A=\mathcal L_X\left(\prod_{j\in A}X(f_{i(j)})\right).
$$
空积给 $M_\varnothing=1$、$\Gamma_\varnothing=0$。这些量非负，由翻号分别只在偶数和奇数阶可非零。

* 偶表按 $M_D$ 赋权。在 $M_D>0$ 时，存在槽的随机分划，每块含偶数个槽，给各块独立公平符号，槽号记 $\xi_j$，使
  $$
                    E\prod_{j\in A}\xi_j
                          =M_A M_{D\setminus A}/M_D .
  $$
* 奇表按 $\Gamma_D$ 赋权。在 $\Gamma_D>0$ 时，存在槽的随机分划，恰好一块 $H$ 含奇数个槽，其余块含偶数个槽。仍按块给独立公平符号，则
  $$
  \boxed{\begin{aligned}
       E\prod_{j\in A}\xi_j
                  &=M_A\Gamma_{D\setminus A}/\Gamma_D,\\
       E\left[\xi_H\prod_{j\in A}\xi_j\right]
                  &=\Gamma_A M_{D\setminus A}/\Gamma_D .
  \end{aligned}}                                                    \tag{1}
  $$
  特别地，$E(\xi_H\xi_j)=\Pr(j\in H)$。

在有限格先将槽落实到各站。偶表用一份无源电流加一份全部槽为源的电流，取合并图诱导的槽分划。奇表在第二份源内另加远站 $o$，取其分量所含的槽为 $H$。各站源都按模二计，包括落实在同一站的多个槽。给定全部多重边，沿分量内路径改第一色源为 $A$，可行条件正是 $A$ 在每块为偶数。奇表要多乘 $\xi_H$ 时，改第一色源为 $A$ 加 $o$。等数着色即得各式，未归一的权为相应的两份配分乘积。再乘各槽的非负格窗权对站位求和，右边直接分成两份槽矩之积。远站取正窗亦同。经耗尽、远端和格距极限，可用远端稿的磁荷传递或先留固定远窗，所有槽矩收敛。分划数有限，故有子列给出要求的分划律，矩公式不依赖所选子列。两种零权表直接略去。

## 有限随机表

给定 $\lambda_i>0$，记 $h=\sum_i\lambda_i f_i$。偶表或奇表分别以概率
$$
           \frac{M_D}{M(h)}\,\prod_i\frac{\lambda_i^{N_i}}{N_i!},
             \qquad
           \frac{\Gamma_D}{\Gamma(h)}\,
                         \prod_i\frac{\lambda_i^{N_i}}{N_i!}        \tag{2}
$$
选择各标签的槽数 $N_i$，再按上一节取分划、块号。$\Gamma(h)>0$ 由一次项得到。各式收敛由固定窗的任意指数矩及远端一阶范数上盖保证，特别地总槽数有任意指数矩。可在同一标签内对分划作随机置换对称化。

令 $U=\sum_i\lambda_i u_i f_i$，$V=\sum_i\lambda_i v_i f_i$，每个槽取因子 $u_{i(j)}+v_{i(j)}\xi_j$。$E_0,E_*$ 分别表示偶、奇表期望，则
$$
 \boxed{\begin{aligned}
 E_0\prod_{j\in D}(u_{i(j)}+v_{i(j)}\xi_j)
                     &= M(U)M(V)/M(h),\\
 E_*\prod_{j\in D}(u_{i(j)}+v_{i(j)}\xi_j)
                     &=\Gamma(U)M(V)/\Gamma(h),\\
 E_*\left[\xi_H\prod_{j\in D}(u_{i(j)}+v_{i(j)}\xi_j)\right]
                     &=M(U)\Gamma(V)/\Gamma(h).
 \end{aligned}}                                                     \tag{3}
$$
这由 (1) 逐项展开和二项式系数约去阶乘得到，亦可取复参数。若 $u_i=1$，取 $v_i=s_i/\lambda_i$，前两行都给 $M(\sum_i s_i f_i)$，第三行乘 $L(h)$ 给 $\Gamma(\sum_i s_i f_i)$。因此无需把剂量送到无穷，所有有限阶混合矩和带磁荷的混合矩都是**互异槽的有号阶乘矩**。不能直接将该乘积换成槽号之和的普通指数。

## 指定一枚奇块内槽

固定标签 $i$。在奇表中对 $H$ 内标签为 $i$ 的槽各计一次，去掉被计的一个槽，其余槽的标签计数为 $D'$。则对任意非负函数 $\Phi$，
$$
             \boxed{\quad
        E_*\sum_{\substack{j\in H\\i(j)=i}}
                        \Phi(D\setminus\{j\})
               =\frac{\lambda_i m_i}{L(h)}\,E_0\Phi(D') .
                    \quad}                                        \tag{4}
$$
此处 $\Phi$ 只读标签计数。由 (1)，给定表后每个该标签的槽属于 $H$ 的概率为 $m_i M_{D\setminus\{j\}}/\Gamma_D$。乘 (2) 并加总，$N_i/N_i!$ 化为 $1/(N_i-1)!$，即证 (4)。

剩余槽的**分划**有额外的影响。给定 $j\in H$，在有限格沿 $o$ 到 $j$ 的所在站 $x$ 换源，得到两份源分别为 $ox$ 与剩余槽的独立电流。反向时 $ox$ 电流本身强制连通。故有限格上可先按普通偶表抽剩余槽和相应有源电流，再把平常的无源电流改为独立的 $ox$ 电流，$x$ 的分布按格窗乘 $K(o,x)$ 归一。到磁荷极限时，$x$ 的物理位置边际即 $f_i/m_i$。可按相同的分划子列理解这个操作。不能把有源电流当作只加一条独立路径而不改其余边。

若有两层独立场，第一层取奇表、第二层取偶表，按 (4) 的计数归一后删点，剩余两层标签的联合律就是两份普通偶表的乘积。反过来第二层取奇表、第一层取偶表，删点后亦然。不要求两层同律、同振幅或用同一剂量。

## 由有号经验和逼近普通读取

现在取所有 $\lambda_i=\lambda\to\infty$，$h_0=\sum_i f_i$，$h=\lambda h_0$。定义
$$
                Z_i^{(\lambda)}
                   =\lambda^{-1}\sum_{j:i(j)=i}\xi_j .
$$
偶、奇表的向量 $Z^{(\lambda)}$ 都弱收敛到 $(X(f_i))_i$，且对任意有界连续 $\Psi$，
$$
 \lim_{\lambda\to\infty}
          L(h) E_*[\xi_H\Psi(Z^{(\lambda)})]
                =\mathcal L_X(\Psi((X(f_i))_i)).                    \tag{5}
$$
允许至多线性增长的连续 $\Psi$。

先给出一个所需的剂量估计。固定非负紧支光滑窗 $f$，有
$$
        (\log M)'(\lambda f)[f]=o(\lambda),
              \qquad \lambda L'(\lambda f)[f]\le L(\lambda f).     \tag{6}
$$
第二式由 GHS 凹性和零点值。第一式可把支撑按宽 $r$ 的网格用光滑非负单位分解写成 $f=\sum f_P$，各 $f_P$ 支在 $O(r)$ 球内，重叠度有界。GHS 给磁化逐源次可加，故左边至多 $\sum_{P,Q}D\log M(\lambda f_Q)[f_P]$。相邻球用 $\lambda E X(f_Q)X(f_P)$，总和至多 $C_f \lambda r^{d-2b_*}$，其中 $d=3$ 或 $2$，滑动上端 $b_*<3/4$。对每对非相邻球保持固定正距，源上的磁化由在该球上全正的磁化上盖。格上先将 $f_P$ 每一站投到距源正距的小壳，绝对值上盖为对应尺度的一臂，传到切线场单位后得与 $\lambda$ 无关的上盖。所用的是[有号局部投影](../../20261211-tangent-uniqueness/higher/signed.md)的单站上界，亦可用[接线臂](../../20261211-tangent-uniqueness/box/sector.md)。故固定 $r$ 后这些项的和为 $O_{f,r}(1)$。除以 $\lambda$，先送 $\lambda\to\infty$ 再送 $r\downarrow0$ 即证 (6)。

对给定实 $s_i$，在 (3) 用 $u_i=\cosh(s_i/\lambda)$，$v_i=\sinh(s_i/\lambda)$，得到普通指数矩。此时 $V\to\sum s_i f_i$，而 $h\le U\le (1+C_s/\lambda^2)h$。由 (6) 和单调性，$M(U)/M(h)\to1$、$\Gamma(U)/\Gamma(h)\to1$。因此前两行给到目标场的矩母函数收敛，亦有任一固定正指数的一致上盖。第三行乘 $L(h)$ 同理。$L(h)$ 一致有界由固定支撑远端一阶范数上盖，因为 $\Gamma(h)\le C E e^{X(h)}$。故这些带号测度的全变差由同一可紧且有一致指数尾的正测度控制，任何弱聚点的指数矩都等于目标值，按唯一性得 (5)。同样 (6) 还给 $E_0|D|,E_*|D|=o(\lambda^2)$，因为其均值分别为沿剂量对数方向求导的 $\log M,\log\Gamma$。

## 梯度所在的背景

例如 $X,Y$ 独立，分别取上述相同的 $k$ 个窗和剂量 $\lambda$，令 $G$ 为奇光滑函数，所有一阶导数有界。用第一层的奇块 $H$，将该块的每个槽号同时从负一改到正一。以 $Z_X^{(\lambda,t)}$ 表该块号被替换为 $t\in[-1,1]$ 后的经验和。记 $E_{X;i}$ 为 (4) 中计入一枚标签 $i$ 的槽后归一的期望，保留该槽、分划和其它符号。第二层取独立的偶表。由微积分和 (4)、(5)，
$$
 \boxed{\quad
 \mathcal L_X E_Y G((X(f_j)+Y(f_j))_j)
     =\lim_{\lambda\to\infty}\sum_i m_i E_{X;i}
            \int_{-1}^1
                \partial_i G(Z_X^{(\lambda,t)}+Z_Y^{(\lambda)})
                                                      \frac{dt}{2}.
 \quad}                                                            \tag{7}
$$
零质量标签略去。换层给相同公式。若第一层另乘正振幅 $a$、第二层乘 $b$，在和内给两个向量相应乘数，右边外系数变为 $a m_i$ 或 $b m_i$。用对称性也可把第二层改成负号并相应调整远端符号。

因此，若 $G$ 各坐标递增，两边的梯度均在相同的删点后标签分布上作非负积分。尚未证明添加远端有源电流及插值块号后的两个梯度积分可比。尤其 (4) 没有声称在已给定 $H$ 内槽时，剩下各槽的符号乃至分划也有普通偶表的律。
