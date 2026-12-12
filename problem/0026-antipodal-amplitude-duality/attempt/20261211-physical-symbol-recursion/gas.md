# 任意个同号束缚态的变分生成式

将 [单胶子的两次换根](sister.md) 推到任意粒子数 $n\ge1$。取 [截断稿](sieve.md) 的 $J_h$，即在双标度 $X=\infty$ 的对数多项式上平移 $\log X\mapsto\log X+h$，回到 $X=0$ 取零幂，再作 [全纯代换](scaling.md)。本稿结果适用于 $q^j h^k$ 的长度 $2j-k$，其中 $q=g^2$。乘 $(-1)^k k!$ 得第 $k$ 次收缩。在任意指定的 $k$，只用 $n^2\le k$。由 [双标度稿 (8)](scaling.md) 可加回规范化，再用该稿 (3) 恢复复横向两个变量乃至实线上的所有同一字母连续收缩。仍以该稿物理输入为条件。

## 公式

沿用 [单胶子稿 (8)–(10)](sister.md) 的自由连接字母 $X_0,Z$、共同时间 $\theta_j$、$z(x)=(\sqrt{1+4qx^2}-1)/(2gx)$、$Q,\mathcal H$。取 $n$ 个独立的词槽，每个槽使用**同一组**时间，初值
$$
 P^{\otimes n},\qquad P=(Q-X_0)/2.
$$
$\mathsf L_i,\mathsf R_i$ 分别在第 $i$ 个词左、右连接 $X_0$，所有这些算子可交换。令 $l_i=z(\mathsf L_i),\ r_i=z(\mathsf R_i)$，并置
$$
\begin{aligned}
 \mathcal F_n&=
 \prod_i(1-l_i^2)^n(1-r_i^2)^n
 \prod_{i,j}
 \frac{(1+l_i r_j)^{1/2}}
      {[(1+l_i l_j)(1+r_i r_j)]^{3/4}},
 &\Sigma&=\sum_i(l_i+r_i),\\
 \mathcal K_n(h)&=
 \frac1{n!}\operatorname*{Res}_{\zeta_1=\cdots=\zeta_n=0}
 \Delta(\zeta)^2\prod_i
 \frac{e^{h\zeta_i-q\ell/\zeta_i}\,d\zeta_i}
      {\zeta_i^{2n}\prod_j(1-g r_j/\zeta_i)(1-g l_j/\zeta_i)} ,
 &\ell&=\log Y .
\end{aligned}\tag{1}
$$
$\Delta$ 是递增次幂的 Vandermonde，留数取小量 $g r_j,g l_j$ 的几何展开。把各槽按 shuffle 相乘的线性映射记为 $\operatorname{sh}$。记 $L=L_*$ 为多 Regge 能标对数。则反序后的全纯 $J_h$ 为
$$
\boxed{\displaystyle
 \frac{q^{n^2}}{n!}\ \operatorname{sh}
 \left[
  \Delta(\mathsf L)\Delta(\mathsf R)\,
  \mathcal K_n(h)\,
  e^{\,g(\ell-h)\Sigma/2}\mathcal F_n\,
  \left.\mathcal H P^{\otimes n}\right|_{\Theta(x)=2g(L+h/2)z(x)}
 \right].
}
\tag{2}
$$
外部 $\ell$ 在所有连接之后才作 shuffle 乘法。$\mathcal H$ 是共同时间上的**一个**二次指数，故有跨词收缩。若取反序实线完成，每个 $P$ 在最后以各自独立的切口完成，$\ell$ 变成 $2\log A$。这是因为 [单值完成 (3)](scaling.md) 是 shuffle 同态。$n=1$ 时，$k![h^k]e^{hb}\mathcal K_1(h)$ 恰为单胶子稿 (6) 的标记，其中 $e^{hb}$ 在 (2) 已吸进共同轨迹和外相位。$n=2$ 时 $\mathcal K_2(h)=-h^4/12+O(h^5)$，在 $q^4$ 时
$$
 \tfrac12\operatorname{sh}\left(\Delta(\mathsf L)\Delta(\mathsf R)Z^{\otimes2}\right)
 = Z\shuffle X_0 Z X_0-X_0Z\shuffle Z X_0
 =-2 Z X_0^2 Z .
$$
故 $[q^4 h^4]$ 等于 $Z X_0^2 Z/6$，与 [含常数的行列式 (6)](determinant.md) 一致。

## 第一次换根的行列式

置
$$
 p_i=\xi(s_i),\quad v_i=\xi(t_i),\qquad
 \xi(s)=\frac{s+\sqrt{s^2+4q}}2\sim s.
$$
对两列 $p,v$ 写 $J_{p,v}=\prod_{i,j}(1+q/(p_i v_j))$，$J_{p,-v}$ 相应取负号。标量函数 $V_j(s), r_0(s), B(s),\Theta_j(s)$ 及符号 $Q_j,\epsilon_j$ 见 [单胶子稿](sister.md)。定义总量
$$
 U_j=\sum_i V_j(s_i),\quad V_j=\sum_i V_j(t_i),\quad
 K_j=\sum_i\Theta_j(t_i),\quad C=g(K_1+V_1).
$$

在 [截断式 (5)–(6)](sieve.md) 的最大长度部分，每个 $H(s_i)$ 的局部变分可以引入一个独立 $u_i$。将 $c(s_i)$ 代为 $1/u_i$，$\Theta_j(s_i)$ 代为 $V_j(u_i)-V_j(s_i)$，$B(s_i)$ 代为 $r_0(u_i)-r_0(s_i)$。另乘 $\exp(h\sum_i u_i)$，并把 $\log S$ 改为 $\log S+h/2$。原来的
$\prod H(s_i)\Delta(c(s))$ 连同局部投影成为
$$
 \Delta(1/u)\prod_i\frac{du_i}{u_i(u_i-s_i)} .
$$
除这些 Cauchy 因子和 $\Delta(1/u)$ 外，所有关于 $u_i$ 的乘子在该组内对称。这是因为 [Barnes 稿 (3)](barnes.md) 的二次型只含腿和，初等指数也只有单腿求和，代数 $J_{p,v}$ 不含 $u_i$。于是可按 $u$ 组置换平均。Cauchy 行列式给
$$
 \Delta(1/u)\prod_i\frac{1}{u_i(u_i-s_i)}
 \ \longmapsto\
 \frac{\Delta(u)^2\,\Delta(s)}
      {n!\prod_i u_i^n\prod_{i,j}(u_i-s_j)} .
\tag{3}
$$
两处 $(-1)^{n(n-1)/2}$ 相消。

把 $\zeta_i=\xi(u_i)$ 作为变量。二次指数中的 $u$ 自配对、对其它两组的交叉配对、初等指数和传播依次给出以下总乘子，
$$
 J_{\zeta,\zeta}^{-1}
 \frac{J_{\zeta,p}}{J_{\zeta,-v}}
 \prod_i(u_i/\zeta_i)^n
 \exp\left(h\sum_i\zeta_i-hC-q\ell\sum_i\zeta_i^{-1}\right).
$$
这里已计入 $\exp(h\sum u_i)$，并作全纯对数代换。证明为 [单胶子稿 (3)](sister.md) 中两平方代入总和。$u$ 交叉只用 $\sum V_j(u_i)$ 与 $U_j-\epsilon_j V_j$。两个 Vandermonde 中的
$\Delta(u)^2=\Delta(\zeta)^2\prod_{i<j}(1+q/(\zeta_i\zeta_j))^2$
和雅可比恰好消去 $J_{\zeta,\zeta}^{-1}$。各个 $u_i-s_j=(\zeta_i-p_j)(1+q/(\zeta_i p_j))$ 消去 $J_{\zeta,p}$。故得到 (1) 所定义的 $\mathcal K_n$，暂以 $p_i,q/v_i$ 代 $g r_i,g l_i$，另有 $e^{-hC}$。外部还剩 $\Delta(s)^2$，其中一份来自 (3)，另一份来自裸积分。

除去相位、$\Delta$、Gamma 比和裸逆幂等 [截断稿 (1)](sieve.md) 的原因子，剩余的相对修正为
$$
\begin{aligned}
 &\frac{\exp[-n\sum_i(r_0(s_i)+B(t_i)+2r_0(t_i))]}
      {(J_{p,p}J_{v,v})^{1/2}J_{p,-v}}\\
 &\qquad{}\times
 \exp\left[-\tfrac12\sum_j Q_j
          ((U_j+\epsilon_j K_j)^2+(K_j+V_j)^2)
          +2g\log T\,(U_1-K_1)-2g\log S\,(K_1+V_1)\right].
\end{aligned}\tag{4}
$$
其中不再平移普通对数，$e^{-hC}$ 按上段约定作为乘在 $\mathcal K_n$ 外的因子。

## 正整数自旋的配对

令 $0<Y<1$。取半径很小且互不相同的 $s_i$ 圆，将 $t_j$ 竖线右闭。正实部的极点只能为 $t_j=m_j-s_i$，$m_j\ge1$。$H(t_j)$ 在正整数的极点已被 $R(s_i,t_j)$ 的分母消去。因为取 $t_j$ 留数前不展开 $\Delta(c(t))$，还须检查正整数的余切极点。事实上
$$
 H(t_j)\prod_i R(s_i,t_j)
   =\frac{\Gamma(t_j)}{\Gamma(1-t_j)^{n-1}}
        \prod_i\frac{\Gamma(1-t_j-s_i)}{\Gamma(1-s_i)}
$$
有足够的 $n-1$ 阶零点。正整数处 (4) 的各函数也都是正则的。固定 $q,h$ 阶时，在右侧半整数线上用反射式将 Gamma 比改为至多多项式增长和有界正弦比，余割保留指数衰减。各留数也是自旋的多项式与对数增长乘 $Y^{m_j}$，在所选 $s$ 圆上一致。此操作等价于先取 $s$ 留数后围住各正整数簇。

若两个 $t_j$ 采用同一个 $s_i$，则两个 $t$ 相差整数，$\Delta(c(t))$ 消去整项。故只有一一配对，$n!$ 项相同，因为两份 $t$ 的交替因子同时交换。取
$$
 t_i=m_i-s_i.
$$
每条配对边的 Gamma 留数为 $(-1)^{m_i}\prod_{l=1}^{m_i-1}(1-s_i/l)$。未配对边在此处给
$$
 R(s_j,m_i-s_i)=
 \frac{\Gamma(1+s_i-s_j)}{\Gamma(1-s_j)\Gamma(1+s_i)}
 \frac{s_i}{s_i-s_j}\prod_{l=1}^{m_i-1}\frac{l-s_i}{l-s_i+s_j}.
$$
第一商在原点去掉正权常数后等于一。$\Delta(c(t))$ 同样给 $\Delta(s)/\prod_i s_i^{n-1}$。所以
$$
 \Delta(s)^2\Delta(c(t))\prod_{i\ne j}s_i/(s_i-s_j)
 =(-1)^{n(n-1)/2}\Delta(s)
\tag{5}
$$
在所用长度成立。此处 $\prod_{i\ne j}$ 作用在整个分式上。等式中所有 $s_i-s_j$ 的分母都已消去，不留下嵌套小圆的顺序。更强地，记 $G_{ij}=\Gamma(1+s_i-s_j)/(\Gamma(1+s_i)\Gamma(1-s_j))$，反射式直接给
$$
 (c(t_j)-c(t_i))G_{ij}G_{ji}=(s_j-s_i)/(s_i s_j).
$$
故 $\Delta(c(t))\prod_{i\ne j}G_{ij}=\Delta(s)/\prod_i s_i^{n-1}$ 连同周期也精确成立。

记
$$
 a_j=\sum_i\sum_{l=1}^{m_i-1}V_j(l-s_i),\qquad b=g a_1,\qquad
 Z_j=a_j+(V_j-\epsilon_j U_j)/2.
$$
此时 $K_j=-a_j-V_j$，$C=-b$。式 (4) 与余下 Gamma 有限乘积合并，给出
$$
 \frac{(J_{p,p}J_{v,v})^{-3/4}J_{p,-v}^{-1/2}}
           {\prod_i(p_i v_i)^n}
 e^{-\sum_j Q_j Z_j^2}
 \prod_{i,j}\prod_{l=1}^{m_i-1}
       \frac{\xi(l-s_i)}{l-s_i+s_j}.
\tag{6}
$$
这已包含各 $s_i^{-n},t_i^{-n}$。传播、$\mathcal K_n$ 与 $e^{hb}$ 暂不写出。

## 同时换另一根

取 $\rho_i=p_i$ 或全取 $\rho_i=-q/p_i$。置
$$
 A_j(\rho)=a_j+\frac12\left(V_j+\epsilon_j\sum_i(g/\rho_i)^j/j\right),\quad
 B_\rho=2b+\sum_i(q/v_i-q/\rho_i).
$$
考虑如下微分
$$
\begin{aligned}
 \Omega_n(\rho)={}&
 \Delta(s)\Delta(t)\,
 \frac{(J_{\rho,\rho}J_{v,v})^{-3/4}J_{\rho,-v}^{1/2}}
     {\prod_i(\rho_i v_i)^n}
       e^{-\sum_j Q_j A_j(\rho)^2}\prod_i ds_i\\
 &{}\times\exp\left[
 B_\rho L +\ell\sum_i\left(-s_i+\frac12(q/v_i-q/\rho_i)\right)+hb\right]
 \mathcal K_n(h;-q/\rho,q/v).
\end{aligned}\tag{7}
$$
最后的参数表表示 (1) 中 $g r_i,g l_i$ 两列的替代。仍须先将 $\rho$ 的自由平方合并，使 $J_{\rho,\rho}^{-3/4}$ 成为 $J_{\rho,\rho}^{-1}$。在 $\rho=-q/p$ 时，(7) 恰是 (6) 连同 $\Delta(s)\Delta(t)$、传播和留数微分，再乘 $(-1)^n$。逐步核对如下。

* $a_j$ 的交叉差在每个 $l-s_i$ 与 $s_j$ 的组合上，产生
$$
 \frac1{(1+p_j/\xi(l-s_i))(1-q/(p_j\xi(l-s_i)))}
   =\frac{\xi(l-s_i)}{l-s_i+s_j}.
$$
  $V_j$ 的交叉差给 $(J_{\rho,-v}J_{p,-v})^{-1/2}$，一样消去所需的根式。
* 代数自因子用
$$
 J_{\rho,\rho}=J_{p,p}\prod_i(p_i^2/q)^n,\qquad
 \prod_i\rho_i^n=(-1)^{n^2}\prod_i(q/p_i)^n .
$$
  合并两边的自由平方后，只余 $(-1)^n$。
* $B_\rho$ 变为 $2b+\sum_i(q/v_i+p_i)$。$\ell$ 的系数在 $p_i=s_i+q/p_i$ 下恰为 (4) 的传播加上 $X^{\sum s_i}Y^{-\sum s_i}$ 的贡献。$e^{hb}$ 和小圆的参数也相符。

对 $\rho$ 作变量代换，使用
$$
 \Delta(s)=\Delta(\rho)\prod_{i<j}(1+q/(\rho_i\rho_j)),\qquad
 ds_i=(1+q/\rho_i^2)d\rho_i .
$$
因而 $\Delta(s)\prod ds_i/(\prod\rho_i^n J_{\rho,\rho})$ 变为
$$
 \frac{\Delta(\rho)}{\prod_i\rho_i^{n-1}}
 \prod_{i<j}(1+q/(\rho_i\rho_j))^{-1}\prod_i\frac{d\rho_i}{\rho_i}
 =
 (-1)^{n(n-1)/2}
 \prod_{i<j}\frac{\rho_i-\rho_j}{\rho_i\rho_j+q}
 \prod_i\frac{d\rho_i}{\rho_i}.
$$
这里若用 $\Delta(\rho)=\prod_{i<j}(\rho_j-\rho_i)$，最后的显式号正如所列。反根使二体比值保持不变，同时翻转 $n$ 个对数微分的方向。

**必须处理换根时的二体分母。** 单靠这个有理式的不变性不够。逐项以 $q/(\rho_i\rho_j)$ 展开再换根会把一个无限串的展开方向反过来。先把固定多重集 $\{m_i\}$ 的所有自旋分配相加。除刚刚写出的微分因子外，其余部分含 $\Delta(t)$。把所有纯 $\rho$ 乘子视为对称外参，把 $s$ 在其余部分暂时当作独立变量。取 $s_i=s_j$ 时，交换 $m_i,m_j$ 只使 $\Delta(t)$ 变号，其余涉及自旋的各组 $v,t,a_j$ 只是置换或保持不变。因此这个有限和在 $s=0$ 的收敛幂级数中被整个 $\Delta(s)$ 整除。更具体地，该和在 $s$ 中是交替的。所有 $i-s_j$ 的分母都有非零常数项，按 $q$ 逐阶的解析整除成立。若两个自旋相同，在相应相等点是 $\Delta(t)$ 自身给零。

提出这份 $\Delta(s)$ 后，含两体分母的微分恰为
$$
 \frac{\Delta(\rho)^2}{\prod_i\rho_i^{n-1}}\prod_i\frac{d\rho_i}{\rho_i}.
$$
其 Laurent 系数只有有限的纯负幂，且在 $\rho_i\mapsto-q/\rho_i$ 同时作用下保持不变。余下的因子可按 $s_i,\rho_i,q/\rho_i,g$ 的非负幂展开。$A_j$ 的交叉中每个负耦合幂都有另一个至少 $g^j$ 的因子补足，如同 [单胶子稿](sister.md)。现在可以合法地用形式常数项换根，留数的 $(-1)^n$ 正好抵消上面的代数号。固定多重集先求和不影响 $0<Y<1$ 的绝对收敛。这一换根论证不能直接施加到未对称的被积式上。取完留数后则两种根各自的结果都在同时重标自旋与积分变量下保持不变，故除去置换轨道大小也得到每个分配的留数相等。

## 词变换

由以上步骤，所得为
$$
 \frac{(-1)^{n(n-1)/2}q^{n^2}}{n!}
 \sum_{m_i\ge1}(-Y)^{\sum_i m_i}
 \operatorname*{Res}_{s_i=0}\Omega_n(p).
\tag{8}
$$
$n!$ 来自一一配对数对原 $(n!)^2$ 的约去，$t$ 右闭的 $(-1)^n$ 与原始总号约去，余号只来自 (5)。在大根积分中提出 $\prod_i ds_i/(s_i t_i)$，用 [有序和公式 (8)–(9)](sister.md)。除单颗公式已有的替换外，还有
$$
 \frac{\Delta(s)\Delta(t)}{\prod_i(s_it_i)^{n-1}}
 =\Delta(1/s)\Delta(1/t)
 \ \longmapsto\
 (-1)^{n(n-1)/2}\Delta(\mathsf R)\Delta(\mathsf L).
$$
故总号消去。根式与单腿幂变成 $\mathcal F_n$，各 $j A_j$ 在整个张量积上只需**一个** $\Delta_j$。$B_p$ 变为 $2g\Delta_1$，而 $b=(B_p-\sum_i(q/v_i-q/p_i))/2$，故 $e^{hb}$ 正好平移时间轨迹并在外相位留下 $-hg\Sigma/2$。这证明 (2)。

## 与多标量热核的关系

在三点端取 $2n$ 个标量，一半正色一半负色。假设 [四腿规范 (1)](mass.md) 的初等项系数二推广为 $n$，余下两种总源平方以及交错投影平方照旧。事实上若每条异色边用该稿 (3) 的异色比，每条同色边用同色逆积，则每腿有 $n$ 条异色边、$n-1$ 条同色边，配合一次测度就给出这条推广。这个源计算不确定任意 $n$ 的有理矩阵。

将 [完整原函数 (2)](primitive.md) 的单腿常系数按正色、负色分别作为 $\mathsf L_i,\mathsf R_i$ 的端点连接。正权常数去掉后，单腿 $I_\phi$ 的指数给 $1-z^2$，非热总源平方和异常能量给同一 $\mathcal H$ 及 $h=0$ 的轨迹。热部分对颜色 $\epsilon_\alpha,\epsilon_\beta\in\{1,-1\}$ 的有序对给
$$
 (1+z_\alpha z_\beta)^{-1/4-\epsilon_\alpha\epsilon_\beta/2}.
$$
前一指数来自普通二次型的偶余弦、奇正弦，后一指数来自八边形交错源，见 [中央热主部](collapse.md)。同色为 $-3/4$，异色为 $1/4$，两个方向的异色相乘为 $1/2$。这恰好是 (1) 的 $\mathcal F_n$。裸余切差也产生两份同色 Vandermonde，正是 (2) 的两组连接差。

这就给出对两端共同热、能量与颜色因子的全阶解释，特别对 $n=2$ 不需假设更高标量的推广。它仍未将三点有理矩阵、局域对、小片后裔与 (2) 的 $\mathcal K_n$ 及标记基完全等同。任意次**相同**首槽收缩也未张成所有边界尾。因此本式不能直接作为完整反序定理。


## 进一步的代数消元与复核

可在 (7) 中一次去掉所有表面根式的分数次幂。以 $w$ 表示 $1\le l<m_i$ 的全部 $\xi(l-s_i)$ 组成的列。把 $\sum_j Q_jA_j^2$ 按三组分开，逐对用对数级数，得到
$$
 (J_{\rho,\rho}J_{v,v})^{-3/4} J_{\rho,-v}^{1/2}
  \exp\left(-\sum_j Q_j A_j(\rho)^2\right)
   =\frac{1}{J_{\rho,\rho}J_{v,v}J_{w,w}J_{w,v}J_{w,-\rho}} .
$$
在 (6) 的相应式中，右端的 $1/J_{w,-\rho}$ 换成 $J_{w,-p}$，再乘回那个有限 Gamma 积。于是核对第二次换根只需
$$
 J_{w,-p}\prod_{i,j}\prod_{l=1}^{m_i-1}
       \frac{\xi(l-s_i)}{l-s_i+s_j}=1/J_{w,-\rho},\qquad \rho_i=-q/p_i,
$$
以及自平方和相位的前述处理。这也直接验证了换元后所需的正幂展开。

附 [两粒子检查](check_gas.py)，在本目录运行

~~~sh
uv run python check_gas.py
~~~

程序以精确有理数在 $n=2$ 的六个自旋轨道、十个有序分配上比较 (6)、(7) 和 (2) 的首阶及相对 $q^1$，保留 $h,L,\ell$ 的完整多项式。前两种计算用 (1) 的二阶矩行列式。词端用独立的首阶展开
$$
 \mathcal K_n(h)=
  (-1)^{n(n-1)/2} C_n h^{n^2}
  \left[1+\frac{qh}2\left(\sum_i(\mathsf L_i+\mathsf R_i)-\ell\right)
    +O(q^2)\right],
\quad C_n=\prod_{j=0}^{n-1} j!/(n+j)! .
$$
常数项见 [行列式稿](determinant.md)。一次项只插入 $\sum_i1/\zeta_i$。对未插入的初始留数求和 $\sum_i\partial_{\zeta_i}$，Vandermonde 由共同平移不变，故插入值为原值的 $h/2$。例如 $(1,1)$ 在去掉全局 $q^4Y^2$ 后得
$$
 h^4\left[\frac1{12}
 +q\left(-\frac43+\frac{\ell}3-\frac{\ell^2}{24}
                         +\frac{L\ell}{12}\right)+O(q^2)\right].
$$
这里单个自旋分配的 $q$ 系数不需要保持纯长度，必须完成所有自旋求和后才有前述 HPL 陈述。
