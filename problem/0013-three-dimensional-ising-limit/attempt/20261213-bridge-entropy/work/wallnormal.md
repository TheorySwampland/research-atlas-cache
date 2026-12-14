# 奇异临界图上的远热荷和一致割线估计

## 1　真热法向及消去

用[奇异闭图](wallgraph.md)、[奇异热轴](wallaxis.md)、[更换基点](wallbase.md)、[偶部秩一第 2 节](criticalchannel.md)、[热荷 (1)–(4)][charge]、t1 [热单位][in]及其候选前提。实际段 $|v|\le M$，$X=X_v$，$k(s)=k_X(s)$。不需要远处热幂小于 $3/2$。记
$$
        P^X_{u,s}=\sum_i u_i P^X_{i,s},\qquad
        \ell_v(u)=\Lambda_X(P^X_{u,1}(0)).
$$
得到以下纸面候选，常数对该实际段一致。第一式不调用[混合估计](wallgain.md)。
$$
 \boxed{\begin{aligned}
   \ell_v(e_1)&=a_X>0,\qquad \|\ell_v\|\le C_M ,\\
   \|P^X_{u,s}-\ell_v(u) E^X_s\|_\infty
          &\le C_M |u| k(s)s^{-\gamma}\qquad(s\ge1).
 \end{aligned}}                                                     \tag{1}
$$
这里及后面可减小正幂 $\gamma$。$P^X_{u,1}$ 是实际局部有界偶读数，界一致由[闭图 (1)](wallgraph.md)及[换基 (1)](wallbase.md)。热荷局部一次连续和偶秩一外预测给 (1)。具体可先对附近磁柱取得面对任意远端事件的配对误差，再用局部一次逼近传入这个读数。温度单位取 $\Lambda_X(X(\phi)^2)=1$，$X(\phi)$ 取同一正径向概率窗。$\Lambda_X(E^X_1)=1$ 可直接与远热点配对，分子由相容性为 $K_X$，分母由该单位和热秩一为 $K_X(1+o(1))$，此处表示远处核乘相对因子。于是用[热轴 (1)](wallaxis.md)得首等式。定义里半径一换成任何半径所得荷相同，因外配对完全相同。

## 2　取热荷的球面可以随比较距离一起缩小

还可得某个 $\eta>0$ 使
$$
          \|\ell_v-\ell_w\|\le C_M |v-w|^\eta .
                                                                    \tag{2}
$$
固定 $|u|\le1$，令 $F_y=X(\phi_y)^2$，在两种磁样本下用同一函数。按[偶部秩一](criticalchannel.md)的两端配对，
$$
 \ell_v(u)=
     \frac{\operatorname{Cov}_X(P^X_{u,1}(0),F_y)}
          {\operatorname{Cov}_X(F_0,F_y)}
                 +O_M(|y|^{-\gamma}),
 \qquad \operatorname{Cov}_X(F_0,F_y)\ge c_M |y|^{-2d_+}.           \tag{3}
$$
$d_+<2$ 是热上指数。两团及基准窗的单位一致，由[闭图第 3 节](wallgraph.md)和紧性。$P^X_{u,1}$ 依赖真空，不能把它当成两个样本上同一测试。由[换基第 1 节](wallbase.md)，在 (3) 分子可用
$O_{u,a}=\sum_i u_i O_{i,a}$ 代替，**除以前**误差至多 $C a^\lambda$，$\lambda=d_-+\nu-H>0$。确实把 $O_{u,a}$ 先在各自真空居中再投至球面一，未计入的层给这个上确界尾；$F_y$ 已在外部。

令 $\epsilon=|w-v|$。在 $R\gg|y|\gg1$ 的球上用 $X$ 加 $w-v$ 的差作用。其归一密度在任意固定张局部球面资料上距一的二次范数至多 $C\epsilon R^3$，只需 $\epsilon R^3$ 足够小。把球缩到单位，代表取 $P^X_{i,Rs}$，其模至多 $C s^{-H}$ 于 $0<s\le1$，由 (1) 和小球界。将 $R^3$ 全部放入系数，应用[平直配分](wallbase.md)第 2 节的二阶估计即可。由该稿 (3) 的差作用和[远壁赔率](wallsew.md)，这份边际和 $Y=X_w$ 相差相对 $O((|y|/R)^\alpha)$。所以 (3) 中用固定测试替代后每项期望的改变量至多
$$
            C a^{-H}\big(\epsilon R^3+(|y|/R)^\alpha\big).
$$
涉及体窗的项先分层到有限张球面，再用一致的临界 Wick 矩和半径积分，见[闭图第 3 节](wallgraph.md)，不需要对体窗所在球换律。

取 $R=\epsilon^{-r}$，$0<r<1/3$。取 $a=\epsilon^b$，使 $bH<\min(1-3r,r\alpha)/2$。最后取 $|y|=\epsilon^{-c}$，使 $c>0$ 充分小，则截断、换律误差各乘 $|y|^{2d_+}$ 后仍按正幂趋零。由 (3) 的原始分子分母比一致有界，得 (2)。由[闭图](wallgraph.md)紧段闭，$a_X$ 有严格正下盖。

## 3　奇异割线

另用[混合扣对的幂增益 (1)–(4)](wallgain.md)及其前提。该稿反向只需上面的 (1)。则缩小 $\eta>0$ 有
$$
              \boxed{\quad
                |\ell_v(w-v)|\le C_M|w-v|^{1+\eta} .
                       \quad}                                      \tag{4}
$$
记 $\delta=w-v$，$t=\ell_v(\delta)$，$u_*=\delta-(t/a_X)e_1$。有 $|u_*|\le C_M|\delta|$，$\ell_v(u_*)=0$。只看 $|\delta|\to0$、$t\ne0$。取第一只二幂 $L$ 使 $|t|L^3 k(L)\ge1$，由滑动幂存在，$L\to\infty$ 且该量有共同上盖。

若某列 $|\delta| L^{3-\zeta}k(L)\to0$，$\zeta$ 用[混合稿](wallgain.md)，取半径 $NL$ 球，$N$ 任意固定大整数。分别加 $\delta$ 和 $(t/a_X)e_1$。两份完整二次扣除后的任一固定 $L$ 单位磁矩分子和相应分母之差趋零，由该稿 (2)（两参数为 $O(1),o(L^\zeta)$）。纯热项由[真改键识别](wallhot.md)及[热轴](wallaxis.md)等于实际紧支合计温变 $t$ 的 t1 量，分母有统一严格正下盖，由 t1 [正性][positive]在变换到单位 $L$ 后应用。温度剂量 $t\tau_X(L)$ 模有正上下盖。故归一化后磁矩之差仍趋零。

按[混合稿 (4)](wallgain.md)，第一份磁二点在半径 $lL$ 的窗上距实际 $Y$ 的二点至多
$C_l(l/N)^\alpha (g_Y(L)/g_X(L))^2$，两份共同以 $g_X(L)$ 归一。取固定非负参考窗平方和充分大固定 $N$，由紧支温变参考二次矩的正上下盖，得磁单位比有正上下盖。取同一子列传给两枚实际磁极限和非零温度 $b$，对所有固定 $N$ 同时成立。升温侧固定 $l$ 送 $N$ 到无穷，违反真实质量和临界下盖。降温侧用边长 $2n$ 的方盒磁平均平方，$l=2n$。在 (4) 的证明中，绝对误差对这种平均可取 $C(l/N)^\alpha$ 乘单位比平方，$C$ 与 $n\ge1$ 无关。确实各腿按正体积概率分解，临界 $Y$ 下半径 $r$ 的归一面平均二次范数除以 $g_Y(L)$ 至多 $C(1+r^{-\beta})$，用 $r^2dr/n^3$ 在 $[0,2n]$ 上积分一致有界。因此可令 $N/n$ 取充分大固定常数。由[割线第 4 节](scattertangent.md)所用 t1 有序大盒主簇下盖，第二份有与 $n$ 无关的正下盖，第一份所逼近的临界二次矩则趋零，仍矛盾。两边都只在固定 $n,N$ 先传极限，盒窗用体积逼近。

所以 $|\delta|\gtrsim |t| L^\zeta$。又 $L\gtrsim |t|^{-1/(3-d_-)}$，缩小正幂得 (4)。因此
$$
   J(\xi)z=-\ell_{(j(\xi),\xi)}((0,z))/a_X
$$
在[闭图 (2)](wallgraph.md)的 $D$ 上给 $j$ 一份局部 $C^{1,\eta}$ Whitney 微分资料。事实上由连续性先使相邻点充分近，(4) 中的热坐标差可吸收，得到 Lipschitz 和带余幂的一阶展开，(2) 给微分 Hölder。取 $w=\delta_r v$ 还得 $\ell_v((p_i v_i)_i)=0$。该结论涵盖 $h<2$ 的全部实际有限耦合点。它没有证明 $D$ 必为单点。

[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[in]: ../../20261212-ising-cft-independent/input.md
[positive]: ../../20261212-ising-cft-independent/positive.md
