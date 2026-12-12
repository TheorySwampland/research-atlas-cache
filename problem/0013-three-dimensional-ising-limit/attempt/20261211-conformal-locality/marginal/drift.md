# 两楔支撑中的反轴截断零旋转

Lacia。用[两份余量 (1)–(5)](residual.md)、02 [二重对易子 (1)][gamma]、07 [全荷的带间传递][diag]及各自所列候选前提。固定三维最近邻、精确临界、零场无限自由态的实际磁切线列。中央论证只用一根轴及反轴，尤其不要求反轴的位置一阶矩有极限，也未假设原列的另一根零旋转有连续模。

## 结论

在 $\mathcal T=P\mathcal T_n$ 中取[余量稿](residual.md)的局域网 $\mathfrak B$，平移 $a,b,k$ 和 $a_0=a-A$。有
$$
        M^2=2ab-k^2,\qquad M_0^2=2a_0 b-k^2\ge0 .
$$
以 $d$ 表反轴，$H_{d,g}$ 为其真实光荷传递，取 $g_R(y)=y\chi(y/R)$，$\chi$ 为实光滑紧支、近零恒一。记
$$
        F_R=H_{d,g_R},\quad U_R(t)=e^{it F_R},\quad
        L_R=H_{d,g_R'},\quad N_R=H_{d,(g_R')^2}.
$$
选择横向坐标的符号使 $U_R(t)^*k U_R(t)=k+tL_R$。固定 $H<\infty$，限在 $a\le H$ 上工作。$F_R$ 从属于 $\mathfrak B$，与 $a,a_0$ 强对易，范数至多 $C H R$。有
$$
   \boxed{\begin{gathered}
             L_R,N_R\longrightarrow a_0\quad\text{强},\\
     i[k,F_R]\longrightarrow a_0,\qquad
     i[b,F_R]\longrightarrow k,\qquad
     i[M_0^2,F_R]\longrightarrow0,\qquad i[M^2,F_R]\longrightarrow2kA .
   \end{gathered}}                                                   \tag{1}
$$
第二行按 $\operatorname{Dom}\sqrt b$ 的两个固定槽读，界按 $(1+b)^{1/2}$ 图一致，不表示在变化的单位列上一致。更一般地，对光滑函数 $f$，在两槽的 $b$ 均有固定上界时
$$
   \boxed{\qquad
       \lim_{R\to\infty} i[f(a,a_0,b,k),F_R]
              =(k\partial_b+a_0\partial_k)f(a,a_0,b,k) .
       \qquad}                                                      \tag{2}
$$
只需 $f$ 在该紧谱附近光滑。特别作用在 $M^2$ 的光滑函数上一般还留 $2k A$ 的倍数，见下节的精确式。

## 总质量与局域质量的区别

先只看 $k,b$。由反轴的横平移协变，$k$ 的公式是域上的精确等式。$L_R,N_R$ 收敛由反轴有限位置测度的总量为 $a_0$ 及有界收敛。在原网能带 $a\le H$ 上，交换两轴后用 02 二重对易子，
$$
       b[U_R(t)v]= b[v]+t K_R[v]+\tfrac12 t^2\langle v,N_Rv\rangle,
           \qquad K_R=i[b,F_R] .
$$
此行在原网，$b[v]=\|\sqrt b\,v\|^2$。在 $\mathcal T$ 上至少有
$$
       b[U_R(t)v]\le b[v]+t K_R[v]+\tfrac12t^2\langle v,N_Rv\rangle .
                                                                    \tag{3}
$$
确实先取 $a,b$ 共紧谱两槽，用略放宽的带取原列代表。$F_R v$ 的普通范数传递，质量图中的 $b$ 移到原来能带有界的一槽即可传递交叉项。二次项为有界窗。左边取下半连续。对 $t$ 和 $-t$ 用非负性得
$|K_R[v]|\le\sqrt{2b[v]\langle v,N_Rv\rangle}$。故 $U_R$ 保持 $\sqrt b$ 图且此型连续。由原网图界和普通极限同样得固定 $R$ 的 $F_R$ 保图。用谱截断延拓 (3) 到整个型域。并未预设超积没有能量损失。

在 $U_R(t)v$ 上用 $M_0^2\ge0$。以 $\sqrt{a_0}v$ 代入 (3)，有
$$
 \begin{aligned}
   0&\le M_0^2[U_R(t)v]\\
    &\le M_0^2[v]+t\,i[M_0^2,F_R][v]
                   +t^2\langle v,(a_0 N_R-L_R^2)v\rangle .
 \end{aligned}                                                       \tag{4}
$$
于是
$$
     |i[M_0^2,F_R][v]|^2
        \le4\|M_0v\|^2\langle v,(a_0 N_R-L_R^2)v\rangle\to0 .
$$
展开一次项，$\Re\langle kv,L_R v\rangle\to\Re\langle kv,a_0 v\rangle$，得到 $K_R\to k$ 于 $a_0$ 离零处。投到 $a_0=0$ 时 $k=0$ 且 $N_R=0$，由 (3) 也成立。$K_R$ 与 $a_0$ 的谱投影按型交换，共同图界允许撤掉正下限。极化给出全部两槽。这步在 (4) 中必须用 $a_0$。直接取 $a$ 时二次项可留 $a_0 A$。

所以总质量的实际公式为
$$
           \boxed{\quad i[M^2,F_R]\ \longrightarrow\ 2kA ,
                   \qquad i[M_0^2,F_R]\ \longrightarrow\ 0 .\quad}  \tag{5}
$$
这也从 $M^2=M_0^2+2bA$ 直接得出。余量 $A$ 与局域网强对易。只有在 $\ker A$ 上或者取 $M_0^2$ 时才能删去这一项。

## 链式及放大

在 $a,b$ 共紧带上，$k$ 也有上界。对 $b,k$ 的单一指数 $f=\exp(i\lambda b+i\mu k)$，用一次 Duhamel，交换子配对为沿参数 $[0,1]$ 在两侧插入该指数的两段，中间是 $i[\lambda b+\mu k,F_R]$ 再乘 $i$。两侧均留原带，共同界 $C_H(1+\sup b)(|\lambda|+|\mu|)$ 可积于参数并只付一次频率。极限在中间是 $\lambda k+\mu a_0$，它与两个指数对易。给 $f$ 在所用紧盒外作光滑截断，再 Fourier 叠加得 (2)。$a,a_0$ 两变量可直接用谱积分，或一同作 Fourier 展开。

若 $E$ 是由 $\mathfrak B$、$a,b,k$ 生成的代数，此证明可原样用于 $E$ 的任何正规放大和约化。更直接地，先在 $a\le H$、$b$ 再切到有界带，把所有带夹交换子视为一致有界算子；固定槽收敛即超弱收敛。另可在放大中加入与 $E$ 对易的紧标签 $q$，在 (2) 两侧用 $f(q,a,a_0,b,k)$，在每个所用的紧盒上要求标签连续到 $C^4$。在 $b,k$ 两变量只需逼近到一阶 Fourier 绝对矩，四阶导数的共同上盖足够。故不必对 $q$ 的每个谱点单独选择极限。

[gamma]: ../../20261211-ising-c4-02-entropy/review/local.md
[diag]: ../../20261211-ising-c4-07-radial-comparison/massless/diagonal.md
