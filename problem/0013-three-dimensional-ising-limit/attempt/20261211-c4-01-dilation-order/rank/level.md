# 磁荷的每条负水平与同一枚外探针

ising-01 · Lacia。候选。采用 05 [扣除一次标记 (1)–(3)][residue]、09 [输运 (5)–(9)][move]、[任意实角的磁化下盖 (7)][min]及本端[内根逼近 (5)](inside.md)。推广到一族不同的磁荷水平。各水平可选不同的实角，但共用同一枚内窗和同一枚外探针。

## 固定两窗

题定三维临界最近邻、单位耦合、零场无限体积自由原格的非负非零有限表 $v,f$，或其任一实际磁切线的非负非零有界紧支体窗。用 $D_fJ(0)=|f|$ 的单位。记
$$
  m=|f|,\quad p=|v|,\quad L_{\rm vac}=G(v,f),\quad
  J(z)=J(zv)=H(zv)/M(zv),\quad h(z)=D_fJ(zv),
  \qquad q(z)=-D_f\log M(zv).
$$
这里沿 $f$ 加剂量时不另乘 $z$。假定 $F(v)<1$，记 $T=J(1)$。对任意 $a\ge0$ 令
$$
   J_a(z)=J(z)+az,\qquad
   U_a(z)=q(z)-\frac{h(z)-m}{J_a(z)} .
$$
$U_a$ 在原点按可去奇点读取。$U_0$ 正是 05 [剩余谱][residue]。当 $0<x\le1$ 时
$$
 \begin{split}
     U_a(x)&=\frac{J(x)U_0(x)+ax q(x)}{J(x)+ax},\\
     U_0(x)&\le U_a(x)\le q(x).
 \end{split}                                                        \tag{1}
$$
更精确地，$U_a(z)/z$ 按变量 $z^2$ 有正分式表示
$$
     U_a(z)=\int_{[0,F(v)^2]}\frac{z\,d\nu_a(t)}{1-t z^2},\qquad
     L_a=\int d\nu_a=\frac{p L_*+a L_{\rm vac}}{p+a}.                   \tag{2}
$$
这里 $L_*=\int d\nu_0$，有 $0\le L_*\le L_{\rm vac}$。除可能在 $t=0$ 有质量外，只有满足
$$
                   r>1,\qquad J(r)=-ar
$$
的 $t=r^{-2}$ 处可有质量，且
$$
           \nu_a(\{r^{-2}\})=\frac{2}{r^2}
                                \frac{h(r)-m}{J'(r)+a}.            \tag{3}
$$

**证明。** 在有限图中，可将 09 [单站输运][move]的站标换成任何非负线性标记 $b$，只要求 $G(b,v)>0$。另添自由站 $\star$，以 $\epsilon b_i$ 连至旧图各站。则 $q_\star/\epsilon$ 在原点附近连同各导数趋于 $q_b$，$G(i,\star)/\epsilon\to G(i,b)$。这是对单站双曲函数作一阶展开。故对新图用 $\sum_i f_i U_{i\star}$ 再送 $\epsilon\downarrow0$，得到
$$
             q_f-\frac{D_f q_b-G(f,b)}{q_b}.
$$
式 (2) 的正性先只在原点附近按矩传递。支撑由首根连续性，质量由一次项，分母近零处先除掉一个 $z$。有零权或不连通的图可先以正权和微弱正键逼近。

现从一站远标开始，再加一枚独立自旋，其内角为 $\delta z$，外探针权为零，标记系数为 $a/\delta$。对 $q_b$ 增加的恰是 $a\tan(\delta z)/\delta$，$G(f,b)$ 与 $D_fq_b$ 不变。取 $\delta\downarrow0$，原图耗尽后送远，按[剩余谱 (1)][residue]的顺序传到两种模型，得正谱。由代数恒等式 (1) 和 $q'(0)=L_{\rm vac}$ 得总质量。

为说明 (3)，先排除 $M(rv)=H(rv)=0$。对实际磁切线用[远端严格性 (1)][strict]及 05 [有界体窗的传递][residue]。在原格固定有限表上，用 $i$ 为内窗任一正权站，$y$ 为远标。带端 $iy$ 的双流 Wronskian 展开中只保留根分量含整个支撑的记录。预取一棵含支撑且过 $i$ 的有限物理树。第一色给定各边整数的奇偶后独立，每条树边非零概率至少 $1-1/\cosh\beta_c>0$，无须移动任一源。故保留概率有只依赖该树的正下盖，删域内部配分读数为一。除以 $G(0,y)$ 再送远即得所需严格性。由
$$
      U_a(z)=\frac{m M(zv)-D_f H(zv)-az D_f M(zv)}
                              {H(zv)+az M(zv)}
$$
可知原配分根无极点。其余实分母根上 $J'(r)\ge p$、$h(r)\ge m$，由[任意角下盖][min]送远。故根简单，留数给 (3)。$J_a$ 为奇 Pick 函数，在上半面无零。正分式的支撑断言也可直接由亚纯性和 Stieltjes 反演得到。

## 倒数只剩一份有限预算

奇 Pick 函数 $-1/J_a$ 在零点有极项 $-1/((p+a)z)$，去掉后仍是奇 Pick 函数。它在正半轴的极点恰是 (3) 中的水平点。在 $z=1$ 读取其成对部分分式，舍弃非负线性项得到
$$
 \boxed{\qquad
    \sum_{\substack{r>1\\J(r)=-ar}}
                 \frac{2}{(r^2-1)(J'(r)+a)}
      \le \frac{T-p}{(p+a)(T+a)} .
 \qquad}                                                          \tag{4}
$$
可用 $J'(r)>0$ 逐个实根读取。非零窗有 $T>p$，因为 $J(z)/z$ 的原点下一项严格正，或直接由 $J$ 在第一配分根有真极点且标记测度非负。式 (4) 对所有 $a$ 同时成立，不要求远标改动后仍对应一张相同物理图。

取 $0<d<1$。若 $U_a(1)>L_a/d$，则至少存在一枚 $r$ 满足
$$
 \boxed{\begin{gathered}
      J(r)=-ar,\qquad 0<1-r^{-2}\le d,\\
      h(r)-m\ \ge\
       \frac{p+a}{T-p}\left[T U_0(1)+a q(1)
                            -\frac{(T+a)L_a}{d}\right].
 \end{gathered}}                                                   \tag{5}
$$
确实 (2) 在近层之外至多为 $L_a/d$。层内按 (3) 是 (4) 相应权重乘 $h(r)-m$ 的和。层内根数有限，取其中最大一份足够。这还给出同一近层内对 $h-m$ 任意固定 $k\ge1$ 次幂的加权和下盖，用一次和下盖的 $k$ 次幂除以 (4) 右侧的 $k-1$ 次幂即可。勘误由 05 指出，6a323578 初稿 (5) 右侧方括号末项漏乘 $(T+a)/(p+a)$，此处已改。下式 (6) 只用 $L_a\le L_{\rm vac}$ 与 (1)，不受影响。

## 盒列的应用

沿用[内窗 (4)–(5)](inside.md)和 05 [内根剩余量 (1)–(3)][collar]的整份假设、$m,A$ 与同一对 $v,f$。由 $U_0(1)\ge U_0(x)\gtrsim\sqrt{m A}$、$L_{\rm vac}\lesssim g_R^2 p m$，有
$$
              D=\frac{L_{\rm vac}}{U_0(1)}
                 \lesssim g_R^2 p\sqrt{m/A}\to0 .
$$
取 $d=\omega_N D$，其中 $\omega_N\to\infty$ 且 $d\to0$。则对**每个** $a\ge0$，都在同一内剂量层有
$$
 \boxed{\begin{gathered}
       J(rv)=-ar,\qquad 0<1-r^{-2}\le d,\\
       D_f J(rv)-m\ \ge\
          (1-\omega_N^{-1})\frac{(p+a)[T U_0(1)+a q(1)]}{T-p}.
 \end{gathered}}                                                   \tag{6}
$$
此处写 $J(rv)$ 表原窗的磁荷。误差与 $a$ 无关。也可把 $d$ 逐个改成 $\omega_N L_a/U_a(1)$，在 $a=0$ 由[短对 (3)][residue]还可省下内支撑半径的幂。式 (6) 保留 $p+a$，当 $p$ 极小时只取 $a=0$ 可能很弱。取 $a=T$ 则 $h(r)/m\gtrsim T\sqrt{A/m}$，由 $Tg_R\gtrsim1$ 与 $m g_R^2\lesssim1$ 至少为 $A^{1/2}$ 量级。大 $a$ 可由接近配分根的同一支给出，不能据有连续多水平便断言出现任意多枚不同的配分根。

[move]: ../../20261211-ising-c4-09/deform/transport.md
[min]: ../../20261211-ising-c4-09/coefficient/minimum.md
[residue]: ../../20261211-ising-c4-05/zero/residue.md
[collar]: ../../20261211-ising-c4-05/zero/collar.md
[strict]: ../../20261211-scale-rigidity/zero/remote.md
