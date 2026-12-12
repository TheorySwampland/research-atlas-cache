# 典型表附近保留单向比较就够

取[热浴单向输运](flow.md)的两层自旋原边际 $\mu$，$N$ 个位置，$B$ 足够小，距离 $d(x,y)=C(A(x,y))$。全表直径 $M=C(S)$，$1\le M\le N$。设 $J$ 为这张双层表上的翻号奇函数，且 $\operatorname{Lip}_d J\le C_1$。定义
$$
    d^+(x,y)=C(\{i:\text{至少一层在 }i\text{ 处 }x>y\}),
            \qquad d^-(x,y)=d^+(y,x).
$$
它们满足三角不等式，分别对第一个变量递增、递减，且对任一变量关于 $d$ 为一 Lipschitz。特别 $d(x,x\wedge y)=d^+(x,y)$。

## 缓冲区判据

给固定 $c_1>0$，取充分大的固定 $K_1,K_2$，常数只依模型、$C_1,c_1$。设有两集合 $\mathcal G,\mathcal E$，满足
$$
 \begin{gathered}
     \mu(\mathcal G)\ge 3/4,\qquad \mathcal G=-\mathcal G,\qquad
        \mathcal E\cap\mathcal G=\varnothing,\qquad
           \mu(\mathcal E)\le c_2/M ,\\
     L=K_1\sqrt N\,\log(2+M/\sqrt N).
 \end{gathered}
$$
$c_2$ 为充分小固定数。假设以下比较在 $\mathcal G$ 的 $K_2 L$ 邻域内成立，例外只许出现在起点，
$$
  \operatorname{dist}_d(x,\mathcal G)\le K_2 L,\quad
     x\notin\mathcal E,\quad y\ge x
       \quad\Longrightarrow\quad
       J(y)-J(x)\ge c_1 d(x,y).                                    \tag{1}
$$
那么对每个上集 $U$，$p=\mu(U)$，
$$
 \boxed{\qquad
             E_\mu[J\mathbf1_U]\ge c_3\min(p,1-p).
       \qquad}                                                      \tag{2}
$$
特别地，对任意递增 $F$ 有 $E_\mu[J F]\ge0$。本页直接在两份原格的全符号表上论证。对 $J(x)=J_0(\sigma_i+\tau_{ki}:i\in S)$，可最后只取和表的递增 $F$。

## 向上和向下闭包

每个关于 $d$ 为一 Lipschitz 的函数 $f$ 均有
$$
               E e^{t(f-Ef)}\le e^{C N t^2}\qquad (t\in\mathbb R).
                                                                    \tag{3}
$$
依次给出各坐标。改变当前一枚值，对未给的其余站作[共同热浴耦合](hidden.md#给定和表后耦合隐藏符号)，用原表行列和 $C B$ 的影响矩阵，期望错配数至多 $C B$。因此条件均值的鞅差有常数上盖，Azuma 给 (3)。已知 $E J=0$，所以先对 $\mathcal G$ 再限制 $|J|\le C_2\sqrt N$，$C_2$ 充分大，仍翻号对称且质量至少为 $1/2$。缩小后的集合仍记 $\mathcal G$，其所需邻域不会增大。

定义
$$
           D_\pm(x)=\min_{g\in\mathcal G}d^\pm(x,g),\qquad
                  H_\pm=\{D_\pm\le L\}.
$$
$D_+$ 递增，$D_-$ 递减，二者都在 $\mathcal G$ 为零。因此由 (3)，$E D_\pm\le C\sqrt N$，从而
$$
               1\le Z_\pm=E e^{D_\pm/\sqrt N}\le C .                \tag{4}
$$

考虑 $x\in H_+\setminus\mathcal E,\ y\in H_-$ 且 $x\le y$。取实现两个最小值的 $g_x,g_y\in\mathcal G$，设 $a_x=d^-(x,g_x),a_y=d^+(y,g_y)$。若
$$
          \operatorname{Lip}_d(f-J)\le2\rho,\qquad
              |f|\le (C_2+2)\sqrt N\quad\text{于 }\mathcal G ,
$$
从 $g_x$ 到 $x\wedge g_x$ 用翻号后的 (1)，再回到 $x$ 用振幅上盖，得
$$
             f(x)\le (C_2+2)\sqrt N -(c_1-2\rho) a_x+(C_1+2\rho)L .
$$
同理由 $g_y$ 到 $y\vee g_y$ 得到另一侧。故
$$
     f(y)-f(x)\ge (c_1-2\rho)(a_x+a_y)
                    -2(C_1+2\rho)L-2(C_2+2)\sqrt N .             \tag{5}
$$
若 $a_x+a_y\ge K_3 L$，$K_3$ 足够大，$\rho<c_1/4$，右端非负。若 $a_x+a_y<K_3 L$，则 $d(x,g_x)\le(1+K_3)L$，故选 $K_2>1+K_3$ 即可直接用 (1) 比较 $f(x),f(y)$。此处允许终点属于 $\mathcal E$。不需要 (5) 另有正比于 $d(x,y)$ 的下盖，因为 $g_x,g_y$ 本身可能相隔很远。

## 固定两侧的递增延拓

为确保压缩过程中保留的是同一组 $H_\pm$，需要小扰动在 $\mathcal G$ 的振幅有界。上面只假定其关于 $d$ 的 Lipschitz 常数小。以下用振幅换取 $L$ 的对数因子。

对 $p\le1/2$，先取 $J_0=J-\rho\mathbf1_U$，$\rho>0$ 充分小固定。下面只对
$$
       f=J_0+v,\qquad \operatorname{Lip}_d v\le\rho,\qquad
                          \|v\|_\infty\le\sqrt N
$$
操作。上集的指标关于 $d$ 为一 Lipschitz，故扰动的 Lipschitz 常数至多为 $2\rho$，且在固定的 $\mathcal G$ 上有 $|f|\le(C_2+2)\sqrt N$。因此由上节的两种情形，
$$
      f(x)\le f(y)\qquad
        (x\in H_+\setminus\mathcal E,\ y\in H_-,\ x\le y).           \tag{6}
$$
界中所有常数与 $U,v$ 无关。对于任意这两侧的 $x,y$，把 $y$ 换成 $x\vee y$，仍在 $H_-$，故 $f(x)-f(y)\le C_3 d^+(x,y)$。$C_3$ 为统一 Lipschitz 上盖。于是
$$
 \begin{aligned}
       I_f(y)&=\max_{x\in H_+\setminus\mathcal E}
                           \{ f(x)-C_3 d^+(x,y)\},\\
       r_+(f)&=(f-I_f)_+,\qquad r_-(f)=(I_f-f)_+
 \end{aligned}                                                      \tag{7}
$$
满足 $I_f$ 递增，$r_+(f)$ 在 $H_+\setminus\mathcal E$ 上为零，$r_-(f)$ 在整个 $H_-$ 上为零。所有函数 Lipschitz 常数均有统一上盖。两个残项的上确界范数均至多 $C M$，用任一固定 $g\in\mathcal G$ 上 $I_f(g)=f(g)$ 及直径即可。它们作为 $f$ 的函数在上确界范数下为二 Lipschitz。

## 先推送再抵消

置 $\chi(d)=\min(1,(2d/L-1)_+)$。对 $h_\pm=e^{D_\pm/\sqrt N}/Z_\pm$ 使用[单向热浴 (1)](flow.md)，记相应核为 $T_\pm$。取
$$
           U_\pm r=T_\pm\left(\frac{r\,\chi(D_\pm)}{h_\pm}\right).
$$
由 (4) 及热浴核的保持性，
$$
 \begin{aligned}
       \|U_\pm r\|_\infty
            &\le C e^{-L/(2\sqrt N)}\|r\|_\infty,\\
       \operatorname{Lip}_d(U_\pm r)
            &\le C e^{-L/(2\sqrt N)}
               \big(\operatorname{Lip}_d r+\|r\|_\infty/\sqrt N\big).
 \end{aligned}                                                      \tag{8}
$$
确实，$a\mapsto\chi(a)e^{-a/\sqrt N}$ 在正半轴上的最大值至多 $e^{-L/(2\sqrt N)}$，Lipschitz 常数至多 $C e^{-L/(2\sqrt N)}/\sqrt N$。

取 $K_1$ 充分大，使
$$
        v\longmapsto U_+r_+(J_0+v)-U_-r_-(J_0+v)
$$
在指定的闭集上取值仍在该闭集，且对上确界范数严格压缩。只须 $C(1+M/\sqrt N)e^{-L/(2\sqrt N)}$ 充分小。取不动点 $v$。非负余项 $r$ 按 $T_+$ 耦合，从原样本到终点只会增加，因此
$$
    \operatorname{Cov}_\mu(r\chi(D_+),\mathbf1_U)
                     \ge \operatorname{Cov}_\mu(U_+r,\mathbf1_U).
$$
两边未乘上集时的均值相等。对 $T_-$ 有反向不等式。当 $r=r_-(f)$ 时 $\chi(D_-)r=r$。对于 $r_+(f)$，未覆盖的非负余项支在 $\mathcal E$，协方差至少为 $-p C M\mu(\mathcal E)$。按 (7) 分解，用 $I_f$ 的正关联及不动点等式得
$$
       \operatorname{Cov}_\mu(J_0+v,\mathbf1_U)
            \ge \operatorname{Cov}_\mu(v,\mathbf1_U)
                               -p C M\mu(\mathcal E).
$$
约去 $v$，故 $E[J\mid U]\ge \rho(1-p)-C c_2$，取 $c_2$ 充分小即得 (2)。$p>1/2$ 时取补集并整体翻号。
