# 四分之一 Hardy 型的负指数至少按迹质量增长

[两方向稿 (1)–(5)](stop.md)适用于反例平衡测度。本页给出不假定回归的逐轨道定量结论。核心是一条恰好带负号的交叉公式。不同对数长度处的试探可以相加，长区间只在两个端点各付常数。

## 结论

同一实际切线 $X$ 的偶内部空间，沿用[两方向稿](stop.md)关于内部型、换单位、应力首项及预解式的候选前提，再用 [02 全角 (1)][all] 及 t16w [单余弦比较 (1)][single]。记
$$
   H=M^2,\quad r=\Lambda,\quad
   Q(w)=\|Mw\|^2-\tfrac14\|w/r\|^2,\qquad
   b(X)=\langle\Theta(0)\Theta(e_3)\rangle_X .
$$
用同一字母 $Q$ 写相应实对称型。设 $I=[a,b_1]$ 是对数长度区间，$N_X(I)$ 是以下试探空间中 $Q$ 严格负定子空间的维数上确界，试探空间取为
$$
 w=f(r)\zeta_X+\sum_{j=1}^k g_j(r) C_{p_j},\qquad
 C_p=J_c[p/(H+p^2)],\quad
 \log(1/p_j)\in I,\quad
 f,g_j\in C_c^\infty(e^a,e^{b_1}) .
$$
$k$ 任意有限。对所有实际切线、所有有限区间，有同一组 $c,C>0$ 使
$$
 \boxed{\quad
 N_X(I)\ \ge\ c\int_I b(\sigma_t X)\,dt-C .
 \quad}                                                            \tag{1}
$$
因此每一条与固定集保持正距的全轨道都需要线性增长的负指数。特别是[零双迹回归](return.md)的 (Z+) 中，每个充分宽的固定对数区间都有负方向，可在任意长区间取正比例个，且 Hardy 商均可统一低于 $1/4$。对任何不变概率的遍历分量，只要 $b$ 平均严格正，沿几乎每条轨道在正负两向也都至少线性增长。一般无限回归测度不能推出这样的时间平均。

式 (1) 来自更具体的试探。长度 $|I|\ge 10$ 时，可在该空间中构造
$$
 \boxed{\qquad
    \|w/r\|^2\le C(1+|I|),\qquad
    Q(w)\le C-c\int_I b(\sigma_t X)\,dt .
 \qquad}                                                          \tag{2}
$$
这里没有正式定义 $H-1/(4r^2)$ 的自伴延拓，负指数只读避开两个端点的型。没有把一个任意标量扇区可能违反 Hardy 的事实算入 (1)。

## 1　一枚余弦差的交叉公式

先在当前单位取 $p=1$，写
$$
     \psi=C_1/a_c(1),\quad w_0=e^{-r}\zeta-\psi,\qquad
     \Delta=2\|e^{-r}\zeta\|^2-1/a_c(1)
             =\|w_0\|^2+\|Mw_0\|^2 .
$$
最后一式是 [03 余弦 (1)][neu]。同稿 (3)–(4) 给 $\langle U,w_0\rangle=0$。置
$$
                 u=\sqrt r\,\zeta,\qquad v=\sqrt r\,e^{-r} w_0 .
$$
$u$ 先仅作局部型向量。下面证明
$$
                    \boxed{\quad 2 Q(u,v)=-\Delta .\quad}           \tag{3}
$$
形式上，令 $D=[H,r]$，在正紧带有
$$
 (H-\tfrac1{4r^2})u=(2\sqrt r)^{-1}D\zeta,\qquad
 (H+1)e^{-r}\zeta=-e^{-r}D\zeta .
$$
二式都由 $H\zeta=0$ 和 $[H,f]=f'D-f''$ 得到。故对任一实光滑正紧带平台 $\chi$，
$$
          2 Q(u,\chi v)=-\langle (H+1)w_0,\chi w_0\rangle ,
$$
因为 $(H+1)\psi$ 支在零端。取平台趋一时只需右侧配对收敛。零端不能直接用普通范数的小量。下节给出型估计。

## 2　去零端及跨带相加

先由 [02 全角首项 (1)][all] 取伴随。对任意偶 $z\in\operatorname{Dom} M$ 满足 $\langle U,z\rangle=0$，有
$$
       \|\mathbf1_{r\le l}z\|
           \le C l^{1/2+\eta}(\|z\|+\|Mz\|),\qquad 0<l\le1,          \tag{4}
$$
其中 $0<\eta<1/2$。确实先用 $M\le1$ 和 $1<M\le1/l$ 的二幂带。每带扣去 $(\mathbf1_{r\le l}\zeta)\langle U,z_{\rm band}\rangle$ 后付 $C(lm)^{1/2+\eta}\|z_{\rm band}\|$，$m$ 为带上端。求和用 $1/2+\eta<1$。高于 $1/l$ 的原波付 $l\|Mz\|$，扣项由 $\|\mathbf1_{r\le l}\zeta\|\lesssim\sqrt l$ 和 $\|\mathbf1_{M\le m}U\|\lesssim\sqrt m$ 同样付 $C l\|Mz\|$。全体扣项恰为零。

特别 $z=w_0$ 适用。但 (4) 尚不足以使直接截断 $w_0$ 的图误差消失。因此改在 (3) 右侧只要求**弱型配对**。下面先给 $v$ 的图界，再处理这一点。

取普通二幂段 $l/2<r<2l$ 上的平台 $\theta_l$，各阶导数按比例有界。用
$$
    \|M(F z)\|^2=\Re\langle Hz,F^2 z\rangle+\|F'z\|^2
$$
对 $F$ 作用，并按[两方向稿](stop.md)用平方和分拆得到
$\|M(Fz)\|\le C(\|F\|_\infty\|Mz\|+\|F'\|_\infty\|z\|)$。对 $F=\theta_l\sqrt r\,e^{-r}$，仅有全局导数界不够。为在导数项只用带内范数，可取 $F=K\sin g$，$K=2\|F\|_\infty$，并用 $K\cos g$ 作第二枚乘子。两份质量平方的和恰为 $K^2\|Mz\|^2+K^2\|g'z\|^2$。所以
$$
     \|M(\theta_l v)\|+\|\theta_l v/r\|
           \le C\sqrt\Delta
             \begin{cases}
                  l^\eta,&l\le1,\\
                  e^{-l/4},&l\ge1 .
             \end{cases}                                          \tag{5}
$$
同样 $\|M(\theta_l u)\|+\|\theta_l u/r\|\le C$，用[余弦 (4)][neu]。由局域性，(3) 的左端在任一光滑分割下绝对可和。

现在直接算右端。令 $\chi$ 在 $[2l,L]$ 为一，在 $[l,2L]$ 外为零，按比例平滑。记 $w=e^{-r}\zeta$。因 $(H+1)\psi=U/a_c$，有
$$
 \langle (H+1)w_0,(1-\chi)w_0\rangle
          = \langle (H+1)w,(1-\chi)w_0\rangle .
$$
这里 $U$ 与 $w_0$ 配对为零，乘子在零附近为一。长端直接用图范数。短端中 $w=\zeta+(e^{-r}-1)\zeta$，常波 $\zeta$ 与带内任意测试的质量型为零，允许触零，见[余弦 (3)–(4)][neu]用 $z_b$ 的图极限。给 $(e^{-r}-1)\zeta$ 乘更大的短平台，质量范数至多 $C\sqrt l$，普通范数至多 $Cl^{3/2}$。短平台乘 $w_0$ 的质量范数由上述正弦分拆和 (4) 至多 $C\sqrt\Delta(1+l^{-1/2+\eta})$。故质量配对为 $o(1)$，普通内积亦然，证明 (3)。使用短平台时，互隔长度的图局域性也可由两个不交乘子的二重交换子直接得到，允许一枚乘子在零附近恒一。

## 3　长平台

将第 1 节的向量在 $\sigma_t X$ 处取出，识别回 $X$ 后再乘 $e^t$，记为 $u_t,v_t$。因 $r$ 换成 $e^{-t}r$，$\zeta$ 拉回乘 $e^{-t/2}$，$M$ 换成 $e^t M$，故
$$
 u_t=u,\qquad 2Q(u,v_t)=-\Delta_t,\qquad
 \Delta_t=\Delta_{\sigma_t X}^+(1).
$$
$v_t$ 在原空间是两项径向乘子分别作用于 $\zeta$ 与 $C_{\exp(-t)}$ 的和。令 $\theta_j$ 为对数长度单位分割，(5) 给
$$
    \|M(\theta_j v_t)\|+\|\theta_j v_t/r\|
                  \le C e^{-\eta'|j-t|}\sqrt{\Delta_t}             \tag{6}
$$
对某 $\eta'>0$。分割可取平移同一紧支光滑函数，非负、和为一。因 $Q$ 局域，展开两份分割后只须配相邻带。

取 $F$ 为 $I$ 内的对数平台，距端点二以上为一，端点一以内为零，导数一致有界。写 $U_I=F(\log r)u$。由[两方向稿 (3)](stop.md)，$|Q(U_I)|\le C$，且 $\|U_I/r\|^2\le C(1+|I|)$。每个包含在 $I$ 的整单位格 $[j,j+1]$ 选一个 $t_j$，使 $\Delta_{t_j}$ 不低于该格平均的一半，记总和为 $D_I$。置
$$
                V_I=F(\log r)\sum_j v_{t_j}.
$$
由 (6)、相邻带相配及指数序列卷积的二次范数界，
$$
 \begin{aligned}
       \|M V_I\|^2+\|V_I/r\|^2&\le C D_I,\\
       2Q(U_I,V_I)&=-D_I+O(1).
 \end{aligned}                                                     \tag{7}
$$
第一式对乘平台后的带片仍用 (6)，多一个 $C/r$ 的导数。第二式与不乘平台的交叉和之差，只涉及端点固定宽度内或外部的带，按 (6) 对 $j$ 求和，$\Delta_t$ 一致有界使费用至多常数。取 $w=U_I+\epsilon V_I$，固定 $\epsilon>0$ 充分小，得 $Q(w)\le C-cD_I$，且范数满足 (2) 的首项。

## 4　以应力迹计数

取[单余弦比较][single]的包络 $P(X)=\sum_k e^{-\delta|k|}\sqrt{b(\sigma_k X)}$。分好坏集，在 $P\le K\sqrt b$ 上有 $b\le C_K\Delta$，其余用 $b\le P^2/K^2$。由加权 Cauchy 及区间平移，
$$
     \int_I P(\sigma_t X)^2dt\le C_\delta\int_I b(\sigma_t X)\,dt+C'_\delta ,
$$
因为平移整数 $k$ 的端部损失至多 $2|k|\sup b$。取统一大 $K$ 吸收，得 $\int_I b\le C D_I+C'$。这证明 (2)，未假设任何端点平衡。

在 $I$ 上按 $\int b$ 依次截下固定大质量的区间，末段不足则扔掉。取该质量大于 (2) 中常数比并大于 $10\sup b$。各段严格负，且支撑互有正距，$Q$ 的交叉项为零，故 (1) 成立。当 $b$ 有一致正下盖，所取每段长度有上界，由 (2) 同时得到统一的严格余量。

**剩余问题。** 正质量和余弦支撑给的是 $H\ge0$，这里需要和不同的算子 $1/(4r^2)$ 比较。若能在这些波上排除线性增长的负指数，就排除了所有具有非固定不变概率的动力学。稀疏游走还可用[两方向稿](stop.md)的平衡，但它需要更强的零负方向输入。尚未得到任一上界。

[all]: ../../20261211-ising-c4-02-entropy/tile/even.md
[single]: ../../20261211-conformal-locality/ray/single.md
[neu]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
