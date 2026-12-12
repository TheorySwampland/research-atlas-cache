# 临界稀疏表上的真实自旋保留固定比例的同翻

采用[原格输入](../../REFERENCE.md)、[稀疏表流](sparse.md)、[数字表](digit.md)、[外场变化](variation.md)和[后验行和](row.md)的前提。原格是一份三维最近邻单位耦合、精确临界、零场无限自由态。外部 $\pm f$ 倾斜只用于输运实验，$f$ 是固定非负非零光滑紧支体窗。以下为候选证明，未据此推出 C。

## 结论

取固定正整数 $k$，$R=B^n$，$S=kR$，采用[数字表 (1)](digit.md)的 $E_n\subset [0,R)^2\times\{0\}$。在两张格上分别观测 $i\leftrightarrow ki$，$i\in E_n$。对两种同向正负倾斜的完整产品边际，仍用[真实自旋最优同翻数](sparse.md)的记号 $J$。有
$$
 \boxed{\qquad
    c_{k,f} M_n g_R\le J(E_n)\le C_{k,f} M_n g_R .
 \qquad}                                                           \tag{1}
$$
这里 $M_n=|E_n|\asymp g_R^{-2}$。也可将数字表整体平移到固定倍数的观测盒内，细层平移量同步乘 $k$。上盖由任一层的单站平均变化直接得到。

这组标的间距最小可为固定常数，单点以外的二点行和为 $\asymp n$。若直接依行和作小强度观测，只给 $n^{-1/2}$ 量级的归一下盖。以下使用所有位置的期望对数，避免每一时间档舍去一批位置。

## 单层几何平均

取 $P=R$ 或 $S$，$X_i$ 是该层的表中自旋。沿[稀疏稿 (5)–(6)](sparse.md)的确定性观测流，从标准高斯向量 $Z_0$ 出发，对 $|b'|\le b_0$ 记
$$
     V_i(t)=g_P^{-1}\partial_{b'} Z^{b'}_{t,i},\qquad
     \dot V_i(t)=\frac{c_{t,i}}{2g_P\sqrt t}
                      +\frac12\sum_j C_{t,ij}V_j(t),
$$
其中 $c_{t,i}=\operatorname{Cov}(X_i,X_P(f)\mid Z_t^{b'})$。时间 $t$ 的边际就是 $\sqrt t X+W$，$W$ 标准高斯。故可用[后验行和 (1)](row.md)，其真实布朗观测的终值除以 $\sqrt t$ 与当前表同律。

写 $N=n+1$，$s_0=c_*/N$，取 $0<c_*\le t_0$ 固定。按[数字表 (3)](digit.md)的全行和及后验括号，
$$
       c_{0,i}\ge c_f g_P,\quad 0\le c_{t,i}\le C_f g_P,\quad
       0\le c_{0,i}-E c_{t,i}\le C_f g_P N t .
$$
只保留上面速度公式的源项，积分到 $s=s_0 u^2$，$0<u\le1$。该非负积分由实场上盖控制，但 $c_{s,i}$ 未必逐样本小于 $c_{0,i}$。为给出所需下尾，改用零场上盖 $c_i^0=\operatorname{Cov}_0(X_i,X_P(f))$。在一般 $b'$ 下两者相差 $O_f((b')^2 g_P)$，这个固定误差不能直接代替尾界。下面直接估计沿真实布朗观测的波动。

令 $C_{t,ij}$ 为真实观测后的协方差，$c_{t,i}$ 的鞅项系数为 $T_{ijH}$，$H=X_P(f)$。有
$$
      |T_{ijH}|\le C_f g_P g_{1\vee|i-j|},\qquad
                      \sum_j |T_{ijH}|^2\le C_f g_P^2 N .          \tag{2}
$$
这里第二层的 $i,j$ 用真实格距离。第一式就是[行和稿 (7)](row.md)的体源三点求和。第二式用数字表行和。负漂移 $-\sum_j C_{t,ij}c_{t,j}$ 的绝对值至多 $C_f g_P N$。因此按单时刻边际可传回确定性流的
$$
        E|c_{t,i}-c_{0,i}|\le C_f g_P(\sqrt{Nt}+Nt).
$$
将此误差乘 $1/(2g_P\sqrt t)$ 积分到 $s=s_0u^2$，所得至多 $C_f\sqrt s\,(\sqrt{Ns}+Ns)$。Markov 不等式和 $V_i$ 非减给
$$
       \Pr\{V_i(s_0)\le c_f' \sqrt{s_0}\,u\}\le C_f u .
$$
由负部尾积分，
$$
              E\log V_i(s_0)\ge \tfrac12\log s_0-C_f .             \tag{3}
$$
对数正部可积，因为 $E V_i(t)=\sqrt t\, c_{0,i}/g_P$ 由单时刻边际对 $b'$ 求导得到。

路径上按所有点作几何平均，由 $C_t$ 对称非负，
$$
   \frac{d}{dt}\frac1{M_n}\sum_i \log V_i(t)
           \ge\frac1{2M_n}\sum_{i,j} C_{t,ij}.
$$
在 $[s_0,t_0]$ 上取期望，用[行和 (1)](row.md)。因为
$$
    \int_{s_0}^{t_0}\left[
       \frac1{1+Nt}+\frac1{\log^2(1/t)}\right]\frac{dt}{t}\le C ,
$$
从 (3) 得到
$$
            \frac1{M_n}\sum_i E\log V_i(1)\ge -C_f .               \tag{4}
$$
终时从 $t_0$ 到一只用速度非减。常数可依赖 $k$。

## 两层与真实自旋

用独立初始高斯分别生成两层，在终点给定初始高斯，按[稀疏稿末段](sparse.md)用正率 $r_i(b')=1/2+(2\Phi(Z_{1,i}^{b'})-1)/4$ 取第一层币，$s_i(b')$ 取第二层币。$\Phi$ 是标准正态分布函数。对每个 $|b'|\le b_0$，$E|Z_{1,i}^{b'}|^2=2$，故 (4) 仍对 $V_i$ 换成 $r_i'/g_R$、$s_i'/g_S$ 成立。两者的期望均有常数上盖。取均匀位置后记这两个正变量为 $U,V$。则
$$
 E\log\min(U,V)=E\log U+E\log V-E\log\max(U,V)\ge-C_f,
$$
最后一项用 Jensen。再用 Jensen 得 $E\min(U,V)\ge c_f$，所以两率导数的较小者在均匀位置上的平均至少为 $c_f\min(g_R,g_S)$。积分 $b'$，逐对用两站表，再按[真实自旋传回 (3)](sparse.md)更新，得到 (1)。

## 信息量的缺口

(1) 只在数字表上。这个差别不能靠将面上均匀格站权换成 $1/M_n$ 消去。确实，在零场下
$$
  \operatorname{Var}\left(\frac{1}{M_n g_R}
                     \sum_{i\in E_n}\sigma_i\right)\asymp n+1 ,
$$
由[数字表 (3)](digit.md)和 $M_n g_R^2\asymp1$。对**任意**非负权 $v_i$、$\sum v_i=1$ 仍有下盖 $c(n+1)$，因任一对第 $h$ 级分开的点的二点至少
$$
           c\sum_{l=0}^n Q_l\,\mathbf1_{\{i,j\text{ 同属第 }l\text{ 级块}\}} .
$$
对每层的块权重平方和用 Cauchy，下盖为 $M_l/M_n$。于是每层在除以 $g_R^2$ 后都至少贡献常数。这一方差增长阻止直接使用[格面历史 (2)](plane.md)的相对平滑。尚未在有该历史上盖的表上得到同样的常数下盖。
