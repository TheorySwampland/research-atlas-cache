# 分隔两盒的变分合并，以及两份输入怎样分担三次损失

ising-max-04（t180），Lacia。候选。取[倒磁荷 (1)](series.md)及[变分值 (1)–(6)](energy.md)（9dfe7e62）的全部前提。以下结论对每一行的所有排名复杂度和磁荷大小一致。

## 合并公式

两个盒中分别给定任意有限列光滑非负概率窗 $f_{ij}$ 及严格正的标签概率 $y_i=(y_{ij})_j$，$i=1,2$。选 $p_i>0,\ p_1+p_2=1$，以 $p_i y_{ij}$ 作合并概率。写 $E_i(x)$ 为各家按 $y_i$ 取的变分值，$E(x)$ 为合并后的值。对 $0\le x\le1$ 置
$$
 \begin{aligned}
      D(x)&=\{0\le s_i\le p_i^2,\ \sqrt{s_1}+\sqrt{s_2}\ge\sqrt x\},\\
      P(s,x)&=\sqrt{4s_1s_2-(x-s_1-s_2)_+^2},\\
      V_a(x)&=\max_{s\in D(x)}
           \left\{\sum_{i=1,2}p_i^2 E_i(s_i/p_i^2)+aP(s,x)\right\}.
 \end{aligned}
$$
以两中心距离 $L$、各盒半宽 $r$、$g=g_X(L)$、$g_\pm=g(1\pm C(r/L)^\gamma)$，有
$$
                \boxed{\qquad V_{g_-}(x)\le E(x)\le V_{g_+}(x).
                       \qquad}                                     \tag{1}
$$
不需对任一侧的首根余量下限作假设。每侧只传一条单变量凹函数。全部几何误差在 $P$ 项的系数上。

## 两个标量

先算
$$
       \inf_{R_i>0,\ R_1 R_2\ge a^2}
                       \left(s_1R_1+s_2R_2-x H_a(R)\right)
                 =a P(s,x),                                      \tag{2}
$$
其中 $H_a=(R_1R_2-a^2)/(R_1+R_2)$，$a>0$，$s_i\ge0$。若 $\sqrt{s_1}+\sqrt{s_2}<\sqrt x$ 则左边 $-\infty$。这是将 $R_i$ 同比例送大，利用 $\inf(s_1R_1+s_2R_2)(1/R_1+1/R_2)=(\sqrt{s_1}+\sqrt{s_2})^2$。取等时用相同极限，左边零。若 $s_i=0$ 而 $x\le s_{3-i}$，下盖零来自 $H_a\le R_{3-i}$，让 $R_{3-i}\to0$ 在双曲线上达极限。

其余情形 $s_i>0$。$H_a$ 对 $R$ 凹且各项递增，由
$$
          H_a=\frac{R_1+R_2}4-
                     \frac{(R_1-R_2)^2+4a^2}{4(R_1+R_2)}
$$
可见。记 $A=s_1+s_2$。若 $x\le A$，取 $R_1=a\sqrt{s_2/s_1}$，$R_2=a\sqrt{s_1/s_2}$。此时 $s_i=A\partial_iH_a$，故为边界极小点。若 $A<x<(\sqrt{s_1}+\sqrt{s_2})^2$，取
$$
          R_1=\frac{a(x-s_1+s_2)}{P(s,x)},\qquad
          R_2=\frac{a(x+s_1-s_2)}{P(s,x)} .
$$
直接代入得 $R_1R_2>a^2$、$s_i=x\partial_i H_a$，两种极小值均为 (2)。

## 两次极小的交换

每侧 $u_i=\sum_j f_{ij}/d_{ij}$，$d_{ij}>0$，记 $C_i=\sum_j y_{ij}^2d_{ij}$、$R_i=1/J(u_i)$。在正的首根前域上 $R_i$ 凹，$C_i\ge R_i$。有精确等式
$$
     V_a(x)=
        \inf_{\substack{ F(u_i)<1\\ H_a(R)\ge0}}
             \left(\sum_i p_i^2 C_i-x H_a(R)\right).               \tag{3}
$$
先由 (2) 得右侧不小于左侧。若 $x=1$，$D(x)$ 只有 $s_i=p_i^2$，$V_a=0$。取两份原剂量 $t_{ij}=\epsilon p_i y_{ij}$，$R_i=1/(\epsilon p_i)+O(\epsilon)$，得 (3)。

设 $x<1$。因 $H_a(R)\le(1/R_1+1/R_2)^{-1}\le\sum p_i^2 C_i$，右侧代价至少 $(1-x)\sum p_i^2 C_i$，极小序列所有 $d_{ij}$ 有上盖，又因各份首根约束而远离零。两份 $R_i$ 都有上盖，故 $R_1 R_2\ge a^2$ 使其均离零有距。极小点在两侧各自开域中取得。$H_a(R(d))$ 凹，取很小剂量可严格可行。极小点有乘子 $\lambda\ge x$，满足
$$
     d\left(\sum p_i^2 C_i\right)=
                \lambda\,d H_a(R),\qquad(\lambda-x)H_a(R)=0.
$$
取 $s_i=\lambda\partial_i H_a(R)$。按各自坐标的凸性和此驻点条件，该点使 $p_i^2 C_i-s_i R_i$ 分别全局极小。故 $s_i\le p_i^2$，否则按概率 $y_i$ 取趋零的小剂量就会得到 $-\infty$。再把 $R_i$ 当成两个自由实数，仍由凸性和乘子知它们在 (2) 中取到极小，所以 $s\in D(x)$。于是一对乘子在三处下盖中同时达等，得到 (3)。按上篇 (1)，用 $a=g_-$ 放宽域并将 $1/J$ 换为上盖，用 $a=g_+$ 缩域并换为下盖，得 (1)。

## 两端读数

记 $B_i=E_i(0)$、$B=E(0)$，$\rho_i$ 为各侧最优表的首根留数。则
$$
  \boxed{\quad
   2g_-p_1p_2\sqrt{\rho_1 B_1\,\rho_2 B_2}
        \ \le\ B-\sum_i p_i^2 B_i\ \le\ 2g_+ p_1p_2 .
  \quad}                                                           \tag{4}
$$
下盖在 (1) 取 $s_i=p_i^2\rho_i B_i$，用[平段 (4)](energy.md)。上盖由 $P(s,0)=2\sqrt{s_1s_2}$。另一端 $x\uparrow1$ 时 $P(s,x)\le 2\sqrt{p_1p_2(1-x)}$。事实上 $x>\sum p_i^2$ 时 $P$ 在两份 $s_i$ 上非减，端点代入即得。于是该端误差随 $\sqrt{1-x}$ 一起消失，不将固定加法误差带入三次项。
