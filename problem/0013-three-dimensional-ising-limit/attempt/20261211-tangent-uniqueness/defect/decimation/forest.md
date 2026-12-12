# 随机切盒的单向输运

采用[局部热浴 (1)](patch.md)中的两层原格边际 $\mu$，非对角行和 $B$ 足够小，容量距离 $d$，有向距离 $d^+$，直径 $M=C(S)$。本页允许每个块的密度依赖块外符号，故其作用方向只对块内坐标有要求。对整表的递增延拓改查任意两张表的有向不等式，不假定条件良好事件在块外有特定方向。

## 方向和代价

取一棵分块树，根为 $S$，每次随机取一份子块表。下面使用有限深度，选择可依赖已走过的块，规则不读实际符号。设第 $n$ 层最多 $\Pi_n$ 个结点，$\Pi_n\ge1$ 非减。第 $n$ 层块 $P$ 的站数至多 $m_n$，$m_n\ge1$ 取非增。每个结点取两份非负函数 $D_{P,\pm}(x)$，$D_{P,+}$ 在 $P$ 的两层各坐标递增，$D_{P,-}$ 递减，在 $P$ 之外的坐标可任意变化。设
$$
 \begin{split}
         \operatorname{Lip}_d D_{P,\pm}&\le1,\\
  \left\|E_\mu[e^{D_{P,\pm}/\sqrt{m_n}}\mid x_{S\setminus P}]
                                      \right\|_\infty&\le C_0 .
 \end{split}                                                        \tag{1}
$$
空块取零。树的最后一层可不放函数，等于取零。

固定大常数 $a>0$，选 $L_n\ge\sqrt{m_n}$。对每个方向用后向递推
$$
    V_{P,\pm}(x)=\mathbf1_{\{D_{P,\pm}(x)>L_n\}}+
                 a\, E_{\rm cut}\sum_{Q\text{ 子块}} V_{Q,\pm}(x).
$$
期望只取当前切割。置 $H_\pm=\{x:V_{S,\pm}(x)<1\}$。若 $V_{P,\pm}(x)<1$，该块即有 $D_{P,\pm}(x)\le L_n$，且以至少 $1-1/a$ 的切割概率，其全部子块同时有 $V_{Q,\pm}(x)<1$。这一步不必先在整棵树上同时选好全部切面。

设 $J$ 翻号奇且 $\operatorname{Lip}_d J\le C_1$，已知对所有 $x\in H_+,y\in H_-$，
$$
           J(y)-J(x)\ge c_1 d(x,y)-C_2 d^+(x,y).                   \tag{2}
$$
这里不要求 $x,y$ 可比。存在 $\epsilon>0$ 只依模型、$a,C_0,C_1,C_2,c_1$，使
$$
 \boxed{\quad
  \sum_{n\ge0} b_n e^{-L_n/(2\sqrt{m_n})}
        \left(1+\frac M{\sqrt{m_n}}+
                           M\sum_{j\le n}\frac{b_j}{L_j}\right)
        \le\epsilon,\qquad b_n=a^n\Pi_n
    \quad\Longrightarrow\quad
 E_\mu[J F]\ge c_3\!
       \sup_{\operatorname{Lip}_d Q\le1}|\operatorname{Cov}_\mu(Q,F)|
 \quad}                                                             \tag{3}
$$
对每个递增 $F$ 成立。和式只需包括非末层。$\mu(H_+\cap H_-)>0$ 也由 (1) 和 (3) 的前件得到，因为 $E V_{S,\pm}\le C_0\sum b_n e^{-L_n/\sqrt{m_n}}$。

## 分层切开残项

先对 $\operatorname{Lip}_d Q\le1$ 减去常数使 $\|Q\|_\infty\le M$。取 $f=J\pm\rho Q+v$，其中 $\operatorname{Lip}_d v\le\rho,\ \|v\|_\infty\le M$，$2\rho<c_1$。据 (2)，
$$
        I_f(y)=\max_{x\in H_+}\{ f(x)-C_2 d^+(x,y)\}
$$
逐坐标递增，$r_+=(f-I_f)_+$ 在 $H_+$ 上为零，$r_-=(I_f-f)_+$ 在 $H_-$ 上为零。两份残项的 Lipschitz 常数均有固定上盖，上确界至多 $C M$，且关于 $f$ 的上确界距离为二 Lipschitz。

固定一个方向，略去其下标。置
$$
      \chi_P=\min(1,(2D_P/L_n-1)_+),\qquad
      t_n=a^n E_{\rm tree}\sum_{P\text{ 第 }n\text{ 层}}\chi_P .
$$
在 $r$ 的支撑上 $\sum t_n\ge V_S\ge1$。为使较粗的层不依赖后面各层的振幅，使用一份平滑的望远镜分配。令 $\varphi$ 为 $[0,\infty)$ 上光滑递增函数，$\varphi(0)=0$，$\varphi(s)=1$ 对 $s\ge1$，一二阶导数有固定上盖。取
$$
              q_n=\int_0^1\varphi'\!\left(
                           \sum_{j<n}t_j+u t_n\right)du .
$$
则 $\sum_n q_n t_n=1$ 于 $\{r>0\}$，且
$$
       0\le q_n\le C,\qquad
        \operatorname{Lip}_d q_n\le C\sum_{j\le n} b_j/L_j .
$$

令 $h_P=\exp(D_P/\sqrt{m_n})$，$Z_P=E[h_P\mid x_{S\setminus P}]$。对 $P$ 用[局部核 (1)](patch.md)，得 $T_P$。其证明中 $m_n$ 可用任意不小于块大小的上盖，因为梯度求和与总跳率只用坐标个数上盖。定义
$$
      U_\pm r=\sum_n a^n E_{\rm tree}\sum_{P\text{ 第 }n\text{ 层}}
                                 T_P(r q_n\chi_P Z_P/h_P).
$$
由 (1)，$T_P$ 及 $\log Z_P$ 的振幅保持性，以及只在 $D_P\ge L_n/2$ 的截断，有
$$
 \begin{aligned}
     \|U_\pm r\|_\infty
        &\le C\|r\|_\infty\sum_n b_n e^{-L_n/(2\sqrt{m_n})},\\
     \operatorname{Lip}_d(U_\pm r)
        &\le C\sum_n b_n e^{-L_n/(2\sqrt{m_n})}
              \left[\operatorname{Lip}_d r+\|r\|_\infty
                 \left(m_n^{-1/2}+\sum_{j\le n} b_j/L_j\right)\right].
 \end{aligned}
$$
这些界对差也适用，因为权重 $q_n,\chi_P$ 不随 $f$ 改变。每项只在所取方向移动，故 $E U_\pm r_\pm=E r_\pm$，且
$$
          \operatorname{Cov}(r_+-r_-,F)\ge
                    \operatorname{Cov}(U_+r_+-U_-r_-,F).
$$
用 (3) 前件，$v\mapsto U_+r_+(f)-U_-r_-(f)$ 在所取闭集内取值并在上确界距离下严格压缩。取不动点，用 $I_f$ 与 $F$ 正关联，约去 $v$，对两种符号即得 (3)。
