# 正场对数赔率的次模性与局部切缝

目标是切开[有号格胞](seam.md)中远离异色的一小片结构，允许共同的正钉一直延伸至负钉的相邻一层。给出两个原格比较。第一项适用于任意有限铁磁图，随后回到最近邻三维临界全格。

## 对数赔率

在有限铁磁 Ising 图上用 $\Gamma_h(i,j)$ 表带场截断二点。固定一组非空站 $T$，其余站的场记 $h$，令
$$
               z_T(h)=\frac12\log\frac{\Pr_h(+T)}{\Pr_h(-T)} .
$$
这里 $+T,-T$ 表全为指定号，$T$ 上可取零场。若将 $T$ 收缩成自由站，$z_T$ 恰是该站磁化的 $\operatorname{arctanh}$。对 $i,j\notin T$，有
$$
       \boxed{\qquad h\ge0\ \Longrightarrow\
          \partial_i z_T(h)\ge0,\qquad
                    \partial_{ij} z_T(h)\le0 .\qquad}              \tag{1}
$$
允许 $i=j$。写 $J_T\ge0$ 为固定 $+T$ 向余图施加的场。一次导数是余图场 $h+J_T,h-J_T$ 下的两磁化之差的一半，结论由 FKG。二次导数是对应两协方差之差的一半。由[双流删根 (2) 的证明](../replica.md)，
$$
                      \Gamma_a(i,j)\ge\Gamma_{|a|}(i,j)
                                  \qquad(a\text{ 任意实场}).
$$
事实上该稿的 $U_a\ge U_{|a|}$ 逐根成立，乘零场二点后取期望即可。重合点也可用 $|m_i(a)|\le m_i(|a|)$。于是
$$
           \Gamma_{h-J_T}\ge\Gamma_{|h-J_T|}
                                  \ge\Gamma_{h+J_T}
$$
逐站成立，第二步为正场 GHS。也可直接用[分歧域比较 (5) 后的论证](../../entropy/mass.md)，把两份样本端点的固定条件去掉。以 $D$ 为两份独立 $a$ 场样本的分歧集，给定 $D$ 后上式的协方差为 $\mathbf1_{\{i,j\in D\}}G^{(2)}_D(i,j)$ 的平均，其中上标指双倍键强零场。把 $a$ 换到 $H\ge|a|$ 时，$D$ 随机变小，给出同一比较。

## 同色补钉

取互不交的三组有限站 $A,E,T$，$A$ 上原有正钉，$E$ 上新加正钉。记 $\mu_T^A$ 为只钉 $A$ 后 $T$ 的边际。任取子集 $A_0\subset A$，有
$$
 \begin{aligned}
      \operatorname{osc}\log\frac{d\mu_T^{A\cup E}}{d\mu_T^A}
        &= 2[z_T(+A,+E)-z_T(+A)]\\
        &\le 2[z_T(+A_0,+E)-z_T(+A_0)] .                           \tag{2}
 \end{aligned}
$$
等式因似然比正比于给定 $T$ 记录和 $+A$ 后发生 $+E$ 的概率，其最大、最小分别在 $+T,-T$。不等式是 (1) 的正方向积分，用有限剂量后送到硬钉。有限图可送自由耗尽。对 $T$ 的两边同乘任意非负函数再归一，左边振幅只会减小，因而 (2) 也上盖随后指定 $T$ 内部分站为任意硬钉、读其余站的对数似然比绝对值。改变各处符号得到负钉的同一版本。

现在用[连通紧集 (1)](hausdorff.md)。在三维原格，设 $A_0$ 在半宽 $C_0 R$ 的盒内，满足[加厚稿 (3)](saturation.md)，$E\subset A_0^{+l}$，$\operatorname{dist}(T,A_0\cup E)\ge cR$，$1\le l\ll R$。则
$$
       \boxed{\qquad
       \operatorname{osc}\log\frac{d\mu_T^{A\cup E}}{d\mu_T^A}
                       \le C(l/R)^\epsilon .
               \qquad}                                              \tag{3}
$$
只对 $A_0$ 有几何要求。特别是，$A\setminus A_0$ 可与 $T$ 相邻，亦允许它遮住 $A_0$。若将 $T$ 选为全部负钉与一组观测的并，便只需 $E$ 及其一片足够近的同色邻域与负钉、观测相隔正距。单独用 $T$ 收缩站的磁化差比较会遇到 $z_T$ 的换算常数，此时 $A$ 可能使该站磁化任意近于一。(1) 允许先丢掉 $A\setminus A_0$。

## 有序的有号场

设 $B$ 为各边长不超过 $C_0 R$ 的长方体，$H^-\le H^+$ 是支在 $B$ 内的任意实场，包括无限强度。$L(H)$ 为[磁荷](derivative.md)。对 $\operatorname{dist}(T,B)\ge cR$，
$$
 \boxed{\qquad
       \operatorname{osc}\log\frac{d\mu_T^{H^+}}{d\mu_T^{H^-}}
         \le C g_R [L(H^+)-L(H^-)] .
        \qquad}                                                     \tag{4}
$$
因此可用变动区域孤立时的磁荷差控制任何远侧相同条件下的全部记录。该式也对所有未施场站间的有限观测成立，只需它们组成的 $T$ 满足上述分离。

核对 (4)。沿[近端响应 (1)–(3)](derivative.md)的证明，任意实场 $H$ 有
$$
            \operatorname{osc}_{s} E_H[\sigma_i\mid T=s]
                    \le C g_R b_i(H),\qquad
    b_i(H)=\lim_{|y|\to\infty}\Gamma_H(i,y)/G(0,y).
$$
确实取距 $B$ 为 $K R$ 的 $x$，$K$ 充分大固定。原稿所需 $\Gamma_H(x,y)\ge c G(0,y)$ 可先用 $\Gamma_H\ge \Gamma_{|H|}$ 再用该稿 (2)。[中转 (1)、(2)、(5)](../../../20261211-ising-c4-05/relay.md)适用于任意实场。在 $B$ 外扩 $cR/4$ 和 $cR/2$ 处分别取长方体壳 $J,S$，所须的 $J$ 上小盒可由 $B$ 外无场区中的固定步数 Harnack 链连到 $x$。对 $S$ 记录用中转，得到的振幅界亦上盖对 $T$ 记录的振幅，因为给定 $S$ 后 $i,T$ 条件独立。有限个小 $R$ 必要时可令 $cR/4$ 不足一格的情形另论，下文只用充分大 $R$。

取有限剂量，连接 $H^-,H^+$ 的线段记 $H_t$。对记录 $s$ 的边际对数概率求导，得
$$
       \sum_{i\in B}(H_i^+-H_i^-)
                [E_{H_t}(\sigma_i\mid T=s)-E_{H_t}\sigma_i].
$$
各权非负，取振幅后积分即得 (4)，因为 $\partial_i L=b_i$。最后同一截断两端的无限场，再由有限支持的条件概率公式取极限。与 (2) 同样，(4) 允许在 $T$ 中另作任何共同指定。所有相对比较均可由有限记录延到无限记录的边际。
