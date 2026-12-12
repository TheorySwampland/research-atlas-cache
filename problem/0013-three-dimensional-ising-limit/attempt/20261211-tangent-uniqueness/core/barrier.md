# 有限分隔集上的非负补偿场

有限零场铁磁图上记 $P_J(h)=\log Z_J(h)-\log Z_J(0)$，任意实外场。取非负源 $A,B$，$F$ 与其支撑不交，且每条从一个支撑到另一个的正键路径都碰到 $F$。记 $H=A+B$，$m_i(H)$ 为有场自旋均值。则
$$
 \begin{aligned}
 0\le I_J(A,B)&:=P_J(H)-P_J(A)-P_J(B)\\
 &\le P_J(H)-\min_{b\ge0,\,\mathrm{supp}\,b\subset F}P_J(H-b)
 \le \sum_{i\in F} b_i^*m_i(H),                                  \tag{1}
 \end{aligned}
$$
$b^*$ 是本式的极小点。此外
$$
             m_i(b^*)\le 2m_i(H)\qquad (b_i^*>0).                 \tag{2}
$$
这将[对称面估计](surface.md)中所需的整面平移不变性去掉。这里上盖的是两个正源的交叉磁压，未指定要删除哪批键。

## 两次优化

在逐键闭区间 $0\le K\le J$ 上，取
$$
             V(K)=\min_{b\ge0,\,\mathrm{supp}\,b\subset F}P_K(H-b).
$$
由于所有自旋图样有严格正权且参数集紧，目标在 $b$ 上一致强制增长，严格凸。唯一极小点 $b(K)$ 连续。用相邻参数处的两个极小点分别代入对方目标夹逼差商，得每个允许的单侧偏导
$$
 \partial_{K_{ij}}V=\langle\sigma_i\sigma_j\rangle_{K,H-b(K)}
                         -\langle\sigma_i\sigma_j\rangle_{K,0}
             \le m_i m_j ,
$$
其中 $m$ 取在 $K,H-b(K)$，末步由[任意实场协方差比较](https://arxiv.org/abs/2107.09243)。一阶约束恰为 $m_i\le0$ 于 $F$，且 $b_i(K)>0$ 时 $m_i=0$。这也由[同号与异号场的比较 (4)](surface.md)给出 (2)。

固定 $\epsilon>0$，最大化 $V(K)-\epsilon\sum_e K_e$。在极大点，每一条 $K_{ij}>0$ 的键均有 $m_i m_j\ge\epsilon$，否则略减这条键即可严格增大目标。因此每个仍含键的连通分量上磁化同号且非零。凡碰到 $F$ 的这种分量，全分量磁化为负。由凸性，在该分量上
$$
          0\le P_K(H-b(K))\le\sum_i (H_i-b_i(K))m_i\le0 ,
$$
第一步是零场翻号对称，最后用互补条件。事实上非平凡负磁化分量因此不可能出现。孤立的 $F$ 点也给零压。其余分量至多含一种源，且不受补偿场。它们的磁压和至多是 $P_K(A)+P_K(B)\le P_J(A)+P_J(B)$，用 GKS。把 $K=J$ 代回极大值比较，再令 $\epsilon\downarrow0$，得到 $V(J)\le P_J(A)+P_J(B)$。最后在 $H$ 点取切平面给 (1) 末式。

## 有限补丁的费用

设 $F$ 可分成 $N$ 个集合，每个集合内部的零场二点下界为 $q>0$。写 $M=\sup_{i\in F}m_i(H)$。若 $2M<c_0\sqrt q$，则
$$
                   I_J(A,B)\le C N M^2/q .                          \tag{3}
$$
取其中一块，$u$ 为 $b^*$ 在该块上的限制，$s=\sum_i u_i$。由 (2) 和 GKS，$P_J(u)\le\sum_i u_i m_i(u)\le2Ms$。另一方面利用翻号和二阶矩，$P_J(u)\ge\log(1+q s^2/2)$。若 $s\sqrt q\ge1$，先将 $u$ 缩小到总量 $1/\sqrt q$，再由凸性放回，得 $P_J(u)\ge s\sqrt q\log(3/2)$，矛盾（取 $c_0=\log(3/2)$）。于是 $s\le C M/q$，相加即得。

故若 $F$ 在固定倍 $r$ 的立方内，$M\le K\sqrt{q(r)}$，且原格二点可从下比较（可另有加键），将 $F$ 分成边长 $c_K r$ 的格盒，因 $q(c_K r)\gtrsim q(r)/c_K$，得 $I_J(A,B)\le C_K M^2/q(r)$。先固定 $r$ 再作自由耗尽即可。对于足够弱的源，不分块也可直接应用 (3)。

## 只用线性响应的形式

在同一图上取两个顶点 $a,b$，非负实数 $u,v$，令 $A=tu\delta_a,B=tv\delta_b$，$t\downarrow0$。设 $F$ 全部点对的零场二点至少为 $q$，记零场二点为 $Q$。则
$$
  u v Q(a,b)\le C q^{-1}\left(\max_{i\in F}
                         [u Q(i,a)+v Q(i,b)]\right)^2 .             \tag{4}
$$
这是 (3) 除以 $t^2$ 的直接极限。另可直接在 $t=0$ 做二次型优化。对任意非负权 $u,v$（此处亦可为向量），
$$
       2\langle u,Qv\rangle
       \le \sup_{z\ge0,\,\mathrm{supp}\,z\subset F}
          (2\langle z,Q(u+v)\rangle-\langle z,Qz\rangle).
$$
这由 (1) 缩小源得到，极小点为 $O(t)$，由 (2) 逐点和 $m_i(b^*)\ge\tanh b_i^*$ 保证。因而 (4) 可取常数 $1/2$。当 $A_*=\max_F Q(i,a)$，$B_*=\max_F Q(i,b)$，优化两剂量还得
$$
                           Q(a,b)\le 2 A_* B_*/q .                \tag{5}
$$
