# 阶梯面反复重抽的宏观时间响应

## 1　移动一层，再多次执行

使用[原格阶梯面](clockplane.md)、[台阶边的严格代价](stair.md)和[平面方差](cap.md)及各自的候选输入。以下均为纸面候选。$\xi=P_{-1},\eta=P_0$ 是原格相邻两张自旋面，真面边际为 $\mu$，$T$ 是从整面到下一整面的正自伴 Markov 压缩。阶梯面记作 $\mathcal P_S=\sigma(\xi_{S^c},\eta_S)$。把读数 $f(\eta)$ 投到 $\mathcal P_S$ 再投回 $\eta$，所得转移记作 $C_S$。它是正自伴的 Markov 压缩，$C_\varnothing=T^2,C_{\mathbb Z^2}=I$。定义
$$
 M_S=\tfrac12(C_S+C_{S^c}),\qquad D_S=M_S-T,\qquad K_{S,p}=T+pD_S.
$$
$p\in[0,1]$ 时，这是一步真实平面转移和一步互补阶梯重抽的随机混合。重抽的操作是从当前整面抽一张邻面，在两张面间以相等概率选 $S$ 或补集，保留该阶梯资料并按条件律重抽当前面。每步更新后都只留一张面。没有改温度，$\mu$ 严格不变。

对任意确定 $S$ 有一个共同的 $c>0$ 使
$$
              \boxed{\quad 0\le D_S\le(1-c)(I-T) .\quad}             \tag{1}
$$
对固定周期 $S$，令 $d(S)=h(S)+h(S^c)-1$，其中 $h$ 是[位移稿 (12)](clockplane.md)的有效高度。则
$$
              c_1\mathfrak p(S)\le d(S)\le 1-c,                   \tag{2}
$$
$\mathfrak p$ 是[台阶稿 (1)](stair.md)的台阶边密度。以下结论使 $d$ 成为多层可积累的时间位移。

* 在 $m$ 量级的步数内每步都实施上述混合，局部各层读数的任意固定阶有界联合矩，在 $p=0$ 处的一阶响应，等于把物理层距 $t$ 改成 $(1-pd(S))t$ 的响应，误差 $o_m(1)$。读数可随 $m$ 改变，支持直径 $O(m)$，无需预留不作重抽的平滑区间。可以每步更换图样、平移或错开相位，详见第 3 节。全部矩在 $p=0$ 的 Taylor 余项有与层数无关的 $O(p^2)$ 界。
* 固定图样、重抽概率任取 $p\in[0,1]$，甚至每步都重抽。观察 $m$ 量级的几何随机时间后，任意有界局部读数的自相关增量有严格的双侧估计。下界至少是把原传递速率降到 $1-pd(S)$ 会产生的增量，见第 4 节。并未断言精确线性变速到 $p=1$。
* 宽剪切片上该增量在非固定场处有严格正下盖。即使 $p=1$，上下盖都只用原先的应力迹谱，见第 5 节。这个结果将一个格距的方差放大为宏观量，仍未将耗费在所有格距上求和。

* 第 6–8 节另研究只取单向图样的重抽。稀疏空洞给出冻结、时间排程的严格区别和速度对混合比例的曲率。关于速度曲线的结论保留第 7 节的速度存在前提。

## 2　任意二分的整块更新都有统一谱隙

对同一份 $\mathcal P_S$，令 $A f=E[f(\eta)\mid\mathcal P_S]$，$B f=E[f(\xi)\mid\mathcal P_S]$。由上下分隔和半整数反射，
$$
          A^*A=C_S,\quad B^*B=C_{S^c},\quad A^*B=B^*A=T .
$$
所以 $D_S=(A-B)^*(A-B)/2\ge0$。在有限横截面无限长筒上，还恰有
$$
                         C_{S^c}=T C_S^{-1}T .
$$
因为三套状态空间维数相同且 $T$ 可逆，后者由竖键单站矩阵严格正定、水平权均非零得到。所以 $A,B$ 可逆，代入即知。这给出了 $T$ 是两份往返核的正几何平均的有限维解释。无限面不使用逆算子。

证明 (1) 上界。固定 $\xi$，对 $\eta$ 及其任意已读部分用[方差稿第 3 节](cap.md)中 $h=1$ 的单站 Poincaré 和给定其余图样时两站对数赔率上盖 $C(1+|i-j|)^{-2-2\kappa}$。只给定已读的部分时同一上盖仍成立。下文的条件方差都对这份已给 $\xi$ 的概率计算，常数不依赖图样。

对 $g=g(\eta_{S^c})$，记 $G=E[g\mid\eta_S]$。则
$$
             \operatorname{Var}G
                       \le C E\operatorname{Var}(g\mid\eta_S).      \tag{3}
$$
确实，给定 $\eta_S=x$，记补集条件律为 $\nu_x$。把 $i\in S$ 处反号得 $x^i$。$L_i=d\nu_{x^i}/d\nu_x$ 由有限能一致有界。对两处反号定义 $L_{ij}$。按 Bayes 公式，$L_i L_j/L_{ij}$ 的对数是两站在给定全部余站时的对数交叉比与只给定 $S$ 中余站时的对数交叉比之差，符号依图样。因此
$$
        \left|\int (L_i-1)(L_j-1)d\nu_x\right|
                         \le C (1+|i-j|)^{-2-2\kappa}.
$$
这里用 $\int L_{ij}=1$，近站直接用有限能。按[方差稿第 6 节](cap.md)的 Bessel 证明，
$\sum_{i\in S}|G(x^i)-G(x)|^2\le C\operatorname{Var}_{\nu_x}g$。积分并对 $G$ 使用单站 Poincaré 即证 (3)。无限集可以先对有限个指标作 Bessel，再增至全体；各条件赔率由递增有限资料的鞅极限保持。

故给定 $\xi$ 后，$\eta_S$ 和 $\eta_{S^c}$ 去常数部分的最大相关至多某个 $\rho<1$。两正交投影在去常数空间上的和范数至多 $1+\rho$，于是
$$
 E[\operatorname{Var}(f\mid\xi,\eta_S)+
             \operatorname{Var}(f\mid\xi,\eta_{S^c})]
                       \ge (1-\rho) E\operatorname{Var}(f\mid\xi).
$$
此处已把 $\xi$ 平均回来。$f$ 只读 $\eta$。因 $\mathcal P_S$ 分隔，左边是 $2\langle f,(I-M_S)f\rangle$，右边是 $(1-\rho)\langle f,(I-T^2)f\rangle$。由 $I-T^2\ge I-T$ 即得 (1)，取 $c=(1-\rho)/2$。

对周期 $S$，由[位移稿第 6 节](clockplane.md)极化，有
$$
 \langle u,D_S v\rangle
       = d(S)\langle u,(I-T)v\rangle+o(m^{-1})                    \tag{4}
$$
于两份 $u,v$ 均为正侧距面 $\delta m$ 以上、支在半宽 $Bm$ 与高度 $Bm$ 内的绝对值至多一读数给定底面的预测，$0<\delta<B$ 固定。误差对此类读数一致。确实 $\langle u,C_S v\rangle$ 是该稿的 $J_S$，故主项精确为
$$
 \langle u,(\tfrac12(I-T)^2+\tfrac{d(S)}2(I-T^2))v\rangle ,
$$
与 (4) 相差的二次项为 $O_\delta(m^{-2})$，由两侧都留有比例层数的平滑。若高度和最低层距的比值较大，在[位移稿](clockplane.md)第 2–5 节统一按最低层距取分隔半径，再增大固定横向盒常数即可，估计只用到远端的支撑距离及上确界。取该稿高 $m$ 磁点的有界递增替身，$\langle u,(1-T^2)u\rangle\gtrsim 1/m$，得到 (2) 上界；下界由[台阶稿第 4 节](stair.md)。


## 3　确定步数，任意相位，一阶精确的厚度变化

固定 $k,B,\delta>0$，$k$ 是整数。取 $k+1$ 个水平面读数 $f_0,\ldots,f_k$，绝对值均至多一，在各自面上只读同一半宽 $Bm$ 的方片。间距 $n_j$ 为整数，$\delta m\le n_j\le Bm$。每一步 $a$ 选择确定的周期图样 $S_a$ 和 $0\le p_a\le1$，图样取自固定有限表，允许任意格平移。转移为 $K_{S_a,zp_a}$，$z$ 是共同参数。每次按转移后得到的平面继续下一步。起始分布 $\mu$，这些读数乘积的期望记为 $L_m(z)$。实 $0\le z\le1$ 时是通常的概率期望，复参数时用矩阵乘积定义。

置 $\ell_j=\sum_{a\text{ 在第 }j\text{ 段}}p_a d(S_a)$。用 $L_m^0(s_1,\ldots,s_k)$ 表整条链只用真实 $T$，且各段用 $T^{s_j}$ 的配对，非整层用正谱定义。则
$$
 \boxed{\begin{split}
     L'_m(0)&=-\sum_j \ell_j\,\partial_{s_j}L_m^0(n_1,\ldots,n_k)
                                                      +o(1),\\
     L_m(z)&= L_m^0(n_1-z\ell_1,\ldots,n_k-z\ell_k)
                                     +O_c(z^2)+o_m(1)|z| ,
                              \qquad 0\le z\le1 .
 \end{split}}                                                       \tag{5}
$$
余项一致于上述选择，$O_c$ 允许取决于 (1) 的共同常数。最低阶的真实时间响应可以把每段固定比例改动，不要求一次只变动有界多个格层。

**证明。** 由 $T,D_S\ge0$ 及 $T+|z|p_a D_S\le I$ 于 $|z|\le 1/(1-c)$，有
$$
     |\langle u,(T+zp_aD_S)v\rangle|
          \le \langle u,(T+|z|p_aD_S)u\rangle^{1/2}
                       \langle v,(T+|z|p_aD_S)v\rangle^{1/2}
          \le\|u\|\|v\| .
$$
中间乘以 $f_j$ 也为压缩。故 $L_m$ 在上述圆盘上一致有界于一。由 (2) 的上界，$L_m^0(n-z\ell)$ 在开圆盘内同样解析有界，因为每个指数实部为正。Taylor 余项可用半径严格介于一与 $1/(1-c)$ 的 Cauchy 估计统一上盖。只需比较一次项。

对某段 $n$ 中的一步求导，设离段首、段尾分别有 $j,n-1-j$ 步。该项是 $p_a\langle T^j u,D_{S_a}T^{n-1-j}v\rangle$，$u,v$ 是两侧全部剩余读数的联合预测，二次范数至多一。由反射和分隔，如果 $j,n-1-j\ge\varepsilon m$，两端正是 (4) 的读数，允准外盒常数依赖 $k,B$。用 (4) 求和的误差为 $o_{\varepsilon}(1)$。两端距离小于 $\varepsilon m$ 的部分用 (1) 取绝对值。以段首为例，Cauchy 给出上盖
$$
 C\left(\sum_{j<\varepsilon m}\langle T^j u,(I-T)T^j u\rangle\right)^{1/2}
  \left(\sum_{j<\varepsilon m}\langle T^{n-1-j}v,(I-T)T^{n-1-j}v\rangle
                                                        \right)^{1/2}
       \le C_\delta\sqrt{\varepsilon}.
$$
首和用几何级数，第二和每项至多 $C_\delta/m$。同样控制换为 $p_a d(S_a)(I-T)$ 后的首尾项。先送 $m$ 再送 $\varepsilon$，完成逐步代换。所得同一段首项相加恰为 $\ell_j T^{n_j-1}(I-T)$。由
$$
       \sup_{0\le x\le1}|x^{n-1}(1-x)+x^n\log x|\le C/n^2
$$
换成负的段长导数。证明 (5)。

如果各层距和读数还沿实际切线有极限，只要 $L_m^0(mt_1,\ldots,mt_k)$ 在正实开盒内逐点收敛，其每个时间导数也一同收敛。因为非整时间与整数时间相差 $O(1/m)$，正实部管域内有局部有界的全纯族，重复用一变量唯一性即可。特别单一图样、恒定 $p_a=1$ 时，真实单位时间 $t$ 的变化量为 $-d(S)t$。这一步允许只用格上的 (5)，不用预先给出非零 $z$ 时新链的连续极限。

## 4　几何时间下任意重抽强度的严格上下界

现固定周期 $S$ 和 $p\in[0,1]$。记
$$
 \begin{gathered}
   H=m(I-T),\quad P=mD_S,\qquad
   R_p=(\lambda+H-pP)^{-1},\qquad R_0=(\lambda+H)^{-1},\\
   E_m(u)=\langle R_0 u,H R_0u\rangle,\qquad \lambda>0.
 \end{gathered}
$$
$\lambda R_p$ 就是跑 $N$ 步 $K_{S,p}$ 的平均，其中
$\Pr(N=j)=\lambda m^j/(\lambda+m)^{j+1}$，平均步数 $m/\lambda$。记 $d=d(S)$。对任意前述有界面片读数 $u$，也允许它是距离 $O(m)$ 的有界高侧盒读数在本面上的预测，
$$
 \boxed{\begin{aligned}
 \langle u,[(\lambda+(1-pd)H)^{-1}-R_0]u\rangle -o(1)p
    &\le \langle u,(R_p-R_0)u\rangle\\
    &\le \frac{p}{1-p(1-c)}(d E_m(u)+o(1)).
 \end{aligned}}                                                     \tag{6}
$$
左边第一项至少为 $pd E_m(u)$。两个 $o(1)$ 对 $p$、规定几何内的有界读数一致，允许依赖 $\lambda,S$。特别每步执行的情形仍有严格下盖。这里时间取几何分布的目的在于保留自伴算子的次序，没有从该次序推断所有确定步数的次序。

先证对 $c\le b\le1$ 和 $w=(\lambda+bH)^{-1}u$，
$$
                    \langle w,Pw\rangle
                            =d\langle w,Hw\rangle+o(1).             \tag{7}
$$
用预解的几何展开，在 $j\in[\varepsilon m,Lm]$ 的双重和中套用 (4)。余部在 $H^{1/2}$ 范数下统一小，因为
$\|H^{1/2}T^j\|\le C\sqrt{m/(j+1)}$，几何展开系数至多 $C_{\lambda,c}m^{-1}e^{-c_\lambda j/m}$。小 $j$ 部分之和 $O(\sqrt\varepsilon+m^{-1/2})$，大 $j$ 部分指数小。用 (1) 和 Cauchy 同时去掉 $P$ 项余部，即证 (7)。

在 $R_p$ 的二次变分公式中取试函数 $w=(\lambda+(1-pd)H)^{-1}u$，由 (7) 得下界。另置 $Q=R_0^{1/2}P R_0^{1/2}$，则 $0\le Q\le(1-c)I$。按谱，
$$
            0\le (I-pQ)^{-1}-I\le p Q/[1-p(1-c)] .
$$
左右乘 $R_0^{1/2}$ 并对上界用 (7) 就得 (6)。此处 (7) 只作用于真实的平面转移，允许 $P$ 把大量能量送入格距级别的模式。


## 5　宽剪切片的多步响应

采用[台阶稿第 6 节](stair.md)的宽剪切观测及其条件。取一组不同的正高度 $a_i$ 和实系数 $x_i$。在 $[0,Km)^2$ 水平片高度 $\lfloor ma_i\rfloor$ 上，按该节取 $F_{a_i}$，即该片的 $D=P_3-(P_1+P_2)/2$ 之和乘 $m/K$。令 $u=E[\sum_i x_i F_{a_i}\mid\eta]$。先令 $m$ 沿指定切线列趋无限，再使正整数 $K\to\infty$。以下若未证明极限存在，$\liminf_*,\limsup_*$ 指按此顺序的两次下极限和上极限。置
$$
 \Psi_X(t)=\frac{\pi l_D^2}{2}\sum_{i,j}
            x_i x_j(a_i+a_j+t)b_X(a_i+a_j+t),\qquad
 \mathcal E_X(b)=\int_0^\infty t e^{-\lambda t}\Psi_X(bt)\,dt ,
$$
其中 $b_X(s)=\langle\Theta(0)\Theta(se_3)\rangle_X$，$l_D$ 是该稿的非零格单位。对 $t>0$ 有
$$
 \begin{split}
 \lim_* \partial_p\langle u,K_{S,p}^{\lfloor mt\rfloor}u\rangle\big|_{p=0}
                      &=d(S)t\,\Psi_X(t),\\
 \int_{1-pd}^1\mathcal E_X(b)\,db
  &\le \liminf_*\langle u,(R_p-R_0)u\rangle\\
  &\le \limsup_*\langle u,(R_p-R_0)u\rangle
                \le\frac{pd}{1-p(1-c)}\mathcal E_X(1).
 \end{split}                                                        \tag{8}
$$
所以任何非平坦周期图样和正的重抽概率都会对非固定切线产生几何时间下的严格正代价，只要 $x$ 非零。这包括 $p=1$。在固定场上全部为零。由[逐跳稿第 3 节](twoswitch.md)，非固定时每个 $\Psi_X(t)$ 对高度系数是严格正定的型，因为已知结论可用于 $a_i+t/2$。

证明。先固定 $K$。用[台阶稿第 6 节](stair.md)的比例小立方外预测替换，使 $u$ 来自距离至少 $c_a m$ 的有界盒读数，上盖允许依赖 $K$。由 (4) 作逐步微分，或在 (5) 中只改变中间一段，得到
$$
  \partial_p\langle u,K_{S,p}^{n}u\rangle\big|_{p=0}
           =d(S)(n/m)\langle u,T^{n-1} H u\rangle+o_K(1).
$$
按该稿末段的分离定标、凸性与割线夹逼，将两片的总高度再加 $\lfloor mt\rfloor$，有
$$
                \lim_* \langle u,T^{\lfloor mt\rfloor} H u\rangle
                          =\Psi_X(t),\qquad t\ge0.                  \tag{9}
$$
这里移一步是负的一次导数，故只有该稿中移两步时系数的一半。对非对角高度可逐对使用该稿的同一非负谱，最后线性组合。由[层距稿 (4)](spacing.md)及分离剪切上盖，$\|T^{-\lfloor \delta m\rfloor}u\|_2$ 有不依赖 $K$ 的共同上盖，其中 $\delta>0$ 小于全部 $a_i/4$。负次幂只指将诸片向观测面平移 $\lfloor\delta m\rfloor$ 后再作预测。确实两片间配对的绝对值至多
$C (m/K)^2(Km)^2\sum_{z\in\mathbb Z^2}(m+|z|)^{-6}\le C'$。
所以 (9) 左侧对 $K,m,t$ 有共同上盖，前后移动一个格距只差 $O(1/m)$。在 (7) 右边将 $\langle u,H(\lambda+bH)^{-2}u\rangle$ 展成双重几何和，按 (9) 和指数尾，得极限 $\mathcal E_X(b)$。具体而言，两份几何时间除以 $m$ 后之和趋于两个均值 $b/\lambda$ 的独立指数时间之和，另乘 $\lambda^{-2}$；换元后即所写积分。先固定 $K$ 使用 (9) 中第一次极限，再取 $K$ 极限，前述共同上盖两次都适用。将 (6) 下界按 $b$ 积分，证得 (8)。

**固定步数也有非微分的正值。** 对非固定 $X$ 及上述非零 $x$，任意 $pd>0$，存在 $t_0>0$，使所有固定 $0<t\le t_0$ 满足
$$
 \liminf_*\langle u,(K_{S,p}^{\lfloor mt\rfloor}
                              -T^{\lfloor mt\rfloor})u\rangle
                        \ge \tfrac12pdt\,\Psi_X(0)>0 .            \tag{10}
$$
因为正压缩 $K_{S,p}$ 的 $n$ 次幂至少为 $I-n(I-K_{S,p})$，而
$T^n\le I-n(I-T)+n^2(I-T)^2/2$。留出上段的 $\delta m$ 层有 $\|(I-T)u\|_2\le C/m$，常数与 $K$ 无关。因此左边至少为 $pdt\,\Psi_X(0)-C t^2$，第一项用 (4)、(9)。这给出 (10)。不需把一次展开的 $O(p^2)$ 对固定 $p$ 强行舍去。

## 6　单向重复会冻结，错位频率不能省略

从这里起只用一个方向的 $C_S$，不与补集平均。选 $S^c$ 为间距至少 $l_0$ 的空洞集，$l_0$ 为足够大的绝对常数。令 $P_S f=E[f(\eta)\mid\eta_S]$。在本节 $P_S$ 表投影，区别于整数下标的自旋面。则
$$
 \boxed{\quad c_0(I-P_S)\le I-C_S\le I-P_S,\qquad
                         I-C_S\le I-T^2 .\quad}                    \tag{11}
$$
第二、第三个上盖由所给资料多少即知，第三个还用
$E[f(\eta)\mid\mathcal P_S]=E[f(\eta)\mid\xi,\eta_S]$。

证明下盖。给定 $\eta_S$，空洞 $\eta_{S^c}$ 满足统一单站 Poincaré。见[位移稿第 7 节](clockplane.md)的稀疏空洞证明，去对角的单站影响行列和只需相互间距至少 $l_0$，不要求恰为某个周期。对 $g=g(\xi)$，按[方差稿 (10)](cap.md)的任意修改 Bessel 及条件 Poincaré，
$$
 E\operatorname{Var}(Tg\mid\eta_S)
       \le C\sum_{i\notin S} E|\Delta_i Tg|^2
       \le C' E\operatorname{Var}(g\mid\eta).
$$
该估计同样允许 $g=g(\xi,\eta_S)$，只要 $Tg$ 改读作 $E[g\mid\eta]$。因为变化位置只取 $S^c$，在 Bessel 估计的所有修改里 $\eta_S$ 固定。于是给定 $\eta_S$ 去常数后，将 $(\xi,\eta_S)$ 读数投到 $\eta$ 的范数至多 $\sqrt{C'/(1+C')}<1$。取伴随即得反向界，平方给 (11)。

设 $v=T^m f$，$\|f\|_2\le1$。同一估计给
$$
                 \|(I-P_S)v\|_2^2\le C/m.                          \tag{12}
$$
所以对一切正整数 $n$，
$$
     0\le \|v\|_2^2-\langle v,C_S^n v\rangle\le C/m .
$$
即使 $n$ 远大于 $m$，该读数的自配对仍不发生宏观损失。对固定非空周期空洞，静态一步能量却有
$$
 \langle v,(I-C_S)v\rangle
      =a\langle v,(I-T)v\rangle+o(1/m),\qquad a=2(1-h(S))>0        \tag{13}
$$
于第 3 节规定的有界面片读数，由[位移稿第 6 节](clockplane.md)。严格正值可取先提高 $S$ 再提高其余点的次序，按该稿的系数正下盖和周期平均。故不能把 (13) 的单步系数直接乘以步数。

对有限长的任意排程，每一段重复同一 $C_S$ 任意多步，各段可改用任意符合间距条件的空洞集。若合计 $J$ 段，得到乘积 $U$，则
$$
                        \|(U-I)v\|_2^2\le C J/m .                   \tag{14}
$$
确实任何正压缩 $L$ 都有
$\|Ly-v\|^2\le\|y-v\|^2+\langle v,(I-L)v\rangle$。
把 $Ly-v=L(y-v)-(I-L)v$，用行算子 $(L^{1/2},-(I-L)^{1/2})$ 是压缩即得。取各段的整次幂并逐次应用即可。特别是 $o(m)$ 个变换相位的长段仍然冻结。

反过来，取固定周期空洞 $S^c=l\mathbb Z^2$，$l\ge l_0$。每步独立均匀选一个平移相位，平均转移为 $\bar C$。有
$$
                c_l (I-T)\le I-\bar C\le I-T^2                     \tag{15}
$$
其中 $c_l>0$。为证，把 $l^2$ 组穴位排成任意次序，令 $B_j$ 是第 $j$ 组穴位。先固定 $\xi$，在 $\eta$ 上任意两分的块方差分解有第 2 节的常数，且在额外钉住一部分 $\eta$ 后仍成立。确实条件单站 Poincaré 与条件两站赔率在钉住后仍有同一上盖，故 (3) 的证明逐字适用。将全部站先分为 $B_1$ 及其余，再给定 $B_1$ 将其余分为 $B_2$ 及其余，递推至末组，得到
$$
 E\operatorname{Var}(f\mid\xi)
       \le C_l\sum_{j\le l^2} E\operatorname{Var}(f\mid\xi,\eta_{B_j^c}).
$$
左右即 $I-T^2$ 与 $C_l l^2(I-\bar C)$ 两个型，故得 (15)。

例如 $v$ 取第 2 节末尾的磁预测，留有 $c m$ 层平滑，$\langle v,(1-T)v\rangle\gtrsim1/m$。$n\asymp m$ 时
$$
           \langle v,(I-\bar C^n)v\rangle
               \gtrsim_l\langle v,(I-T^n)v\rangle\gtrsim 1 .
$$
第一步对 (15) 用逆算子反序给 $nx/(1+nx)$ 的保序性，再用 $1-(1-x)^n\asymp nx/(1+nx)$ 于 $0\le x\le1$。第二步由 $\langle v,(1-T)^2v\rangle\lesssim m^{-2}$，先取充分小比例的 $m$ 由二次 Taylor 上盖给严格正下界，再用单调性。这样，一段一段等长使用全部相位，与每步独立均匀取同一批相位，在 $m$ 量级的时间上已有严格区别。每个相位的静态高度完全相同。

## 7　混合真实传递，速度的谱公式

本节固定周期 $S$，先不要求空洞稀疏。设
$$
            L_p=(1-p)T+p C_S,\qquad 0\le p<1 .
$$
以下把所需速度前提单独写出。令 $u_m$ 是第 2 节末的高 $m$ 磁点有界替身的面预测，或任何一列满足 (13)、
$\|u_m\|_2+\|Hu_m\|_2\le C$、$e_m=\langle u_m,H u_m\rangle\ge c_*>0$
且留有 $c_*m$ 层平滑的对应有界盒预测。这里及以下 $H=m(I-T)$。仅假定对每个 $p<1$ 存在数 $b(p)\ge0$，使对固定 $\lambda>0$，
$$
 \langle u_m,(\lambda+m(I-L_p))^{-1}u_m\rangle
       -\langle u_m,(\lambda+b(p)H)^{-1}u_m\rangle\to0 .            \tag{16}
$$
可以沿任一共同无界列取此条件。只要有该预测的真实时间近似就足够，由几何展开或 Laplace 变换即得。特别地，若只给出局部有界面读数的速度结论，可在正时间物理磁切线中用局部有界面柱逼近一份非恒定磁窗的正时间预测；也可直接在 (16) 中采用有界面窗先作比例层数的真实平滑。

结论为存在唯一有限正测度 $\nu_S$ 支于 $[0,2]$，且
$$
 \boxed{\quad
      b(p)=1-p+p\int_{[0,2]}\frac{1-p}{1-p+px}\,d\nu_S(x),
             \qquad \nu_S([0,2])=a=2(1-h(S)).
       \quad}                                                       \tag{17}
$$
这一测度只用速度曲线确定。公式不预设 $b$ 的可微性。

令 $J=m(I-C_S)$，$R=(\lambda+H)^{-1}$，$B=R^{1/2}J R^{1/2}$，则 $0\le B\le2I$。在 $B$ 的谱上取 $B^{1/2}R^{1/2}u_m$ 的向量测度，再乘 $\lambda^2/e_m$，得 $\nu_{m,\lambda}$。由 $J\le2H$，总质量至多二。令 $q=p/(1-p)$，有精确公式
$$
  {\lambda^2\over e_m}
   \langle u_m,[R-(\lambda+H+qJ)^{-1}]u_m\rangle
            =q\int \frac{d\nu_{m,\lambda}(x)}{1+qx}.               \tag{18}
$$
用 (16) 中的谱参数 $(1-p)\lambda$，可在左边将 $H+qJ$ 换成 $b(p)H/(1-p)$，对固定 $\lambda,p$ 的误差随 $m$ 消失。对任一固定 $b'\ge0$，由 $\|H u_m\|\le C$ 和 $e_m\ge c_*$，
$$
 {\lambda^2\over e_m}\langle u_m,[R-(\lambda+b'H)^{-1}]u_m\rangle
                           =b'-1+O_{b'}(1/\lambda) .
$$
先按 $m\to\infty$ 在每个整数 $\lambda$ 上取弱收敛子列，再按 $\lambda\to\infty$ 取弱极限。代入 (18) 得到 (17) 第一式。所取子列与 $q$ 无关，因 (16) 只要求每个固定实参数的收敛。总质量由
$$
       \|H^{1/2}(\lambda R-I)u_m\|_2^2\le C/\lambda,\qquad
           \langle u_m,J u_m\rangle/e_m\longrightarrow a
$$
与 $J\le2H$ 即得。$q=0$ 邻域的幂级数决定全部矩，所以弱极限唯一。

## 8　稀疏空洞下的严格非线性

若空洞非空且如第 6 节相互间距至少 $l_0$，则 (17) 的测度实际支撑在 $[c_0,2]$，其中 $c_0$ 是 (11) 中的统一常数。确实
$$
 J^{1/2} R J^{1/2}\ge J/(\lambda+m)
                    \ge \frac{c_0 m}{\lambda+m}(I-P_S) .
$$
左边杀掉 $P_S$ 的像，与 $B$ 在正谱部分酉等价，因二者是同一算子的两份平方。$\nu_{m,\lambda}$ 没有零点原子。先送 $m$ 即得支撑下盖。由 (17)，
$$
  1-p+\frac{a p(1-p)}{1+p}
         \ \le\ b(p)\ \le\
          1-p+\frac{a p(1-p)}{1-p+c_0p}
             \ \le\ (1+a/c_0)(1-p).                              \tag{19}
$$
按 $b(1)=0$ 延拓后，此函数在整个闭段的一个邻域解析，并满足
$$
 \begin{gathered}
  b'(0)=a-1,\qquad
  b'(1)=-1-\int x^{-1}\,d\nu_S(x)<-1,\\
  b''(p)=-2\int\frac{x}{(1-p+px)^3}\,d\nu_S(x)<0
                        \qquad(0\le p\le1).
 \end{gathered}                                                     \tag{20}
$$
严格号因 (13) 的 $a>0$。故首次微观响应不能直接线性外推到全强度，重复时还会损失一段速度。式 (11)–(15) 不要求 (16)，式 (17)–(20) 均保留 (16) 的前提。[有效速度稿](stairtime.md)已在每个固定周期、$p<1$ 下给出这项前提。[保留站松弛](pinrelax.md)把端点归零与严格凹性扩至任意非空且非整面的周期图样。

## 9　与尺度问题的距离

上述链严格保存全部单面边际，包括一切单面压力和所有水平磁窗的联合律。它在法向上能模拟宏观层距变化到一阶，且全强度下仍保留严格的减速。它本身没有变动平面内长度。对三个轴分别作这组试验时，各自保持的边际也不同，不能把三个算子无条件作为同一个状态空间上的三次更新而相乘。特别是将 (8) 的正增量跨尺度求和，尚无一个可伸缩的不变总量支付这笔和。以固定读数的范数支付单次响应也不够，宽剪切读数随格距改变，在每个格距都可重新获得常数级别的预算。本篇没有得到 C。
