# 空环内腿的真二次荷与局域二次荷相同

Lacia。固定题定三维最近邻临界磁切线列。采用 03 [正规支撑 (1)–(4)][normal]、[慢倍率空环 (1)–(4)][ring]、[有限窗 (1)–(2)][share]、[内菱形收缩 (1)–(2)][cut]和[整条无界横轴外尾 (1)][beyond]，及本端[局域半群 (1)](normal.md)、[算子核 (1)](core.md)、[中央纵窗 (1)](central.md)、[内腿列 (1)–(3)](column.md)所列的候选前提。下文不预设原列右楔有界制备，也不要求纵推进谱紧。

## 结论

取 $N\mathcal E$ 内任意可数表，其中 $\mathcal E=s_-\mathcal P$。在 03 空环稿的构造中可先扩表并令宏观倍率趋无穷充分慢，使等距 $\mathcal C z=[C_i z_i]$ 除了总平移及有限横窗外，还满足
$$
 \boxed{\qquad
     \mathcal C z\text{ 在第一腿的真 }Q_{1,i}\text{ 上谱紧},
       \qquad Q_1\mathcal C=\mathcal C Q^0 .
       \qquad}                                                     \tag{1}
$$
等式按有界连续演算理解。$Q^0$ 是**输入局域**二阶矩，$Q_1$ 来自第一腿的原网整条真二次剖面。第二腿仍只用有限横位置的二阶矩。尤其没有在两腿同时交换原网极限和横权穷尽。

## 选表

先取表的可分扩张 $\mathcal V$，约化物理平移、$Q^0$，并满足空环和有限横窗两稿所用的闭合条件。另对稠密表中的 $v$ 和正有理 $\lambda$，令 $(\lambda+Q^0)^{-1}v$ 被[算子核 (1)](core.md)中一列 $x$ 在 $Q^0$ 图上逼近，把各 $x,Q^0x$ 一并加入。以上操作按轮进行，取并的闭张成。每一轮求图核只用有限横窗的辅助带宽，独立于下文的等距。每个所选 $x$ 取普通能量光滑代表，$Q^0 x$ 记任一代表为 $v_i^x$。按[中央窗 (1)](central.md)固定共同慢倍率上限，包含正整数 $K$ 与二幂 $D\ge2$ 的全部要求。随后按两份空环稿取 $R_i\to_\omega\infty$。倍率取整约定同中央窗稿，若实际几何用未取整倍率，以下宏观有界支撑只须放大一固定倍。

写
$$
      A_i'=H_{1,i,y^2\gamma(y/(KR_i))},\qquad
          Y_i=C_i z_i,\quad w_i=(\lambda+A_i')^{-1}Y_i .
$$
其中 $z\in\mathcal V$ 普通范数有界。先证
$$
    \boxed{\quad
         \lim_\omega\langle w_i,C_i(\lambda x_i+v_i^x)\rangle
                     =\langle \mathcal C z,\mathcal C x\rangle .
     \quad}                                                         \tag{2}
$$

## 同一中央窗的两份配对

取物理单位下 $u,v$ 平移上的紧支光滑概率核 $\rho$，令
$$
   C_i^\rho=\int\rho(p)U_{\Sigma,i}(p)C_i U_i(-p)\,dp .
$$
这是收缩，全部共同平移导数一致有界。由空环稿 (4)，在 $\mathcal V$ 上它仍给同一等距，包括在 $x$ 及 $Q^0 x$ 上。这里固定一枚 $\rho$ 即可，不要求宽度趋零。任一固定宏观有界菱形的局域元在第一腿被此收缩精确交织，因为积分中所有逆平移后的支撑都在半径趋于无穷的内菱形。该观察也适用于 $u$ 厚度趋于零而 $v$ 宽为 $O(R_i^2)$ 的紧窗。

给定 $\epsilon>0$，用[内腿列 (2)](column.md)中的 $\eta_i$ 逼近 $w_i$。$T_{R_i,D,i}$ 与第一腿的 $T'_{R_i,D,i}$ 是中央稿及内腿稿的同一物理窗。对每个固定 $D,K$，沿超滤最终有
$$
      \langle T'_{R_i,D,i}\eta_i,C_i^\rho x_i\rangle
                 =\langle (C_i^\rho)^*\eta_i,T_{R_i,D,i}x_i\rangle .
                                                                    \tag{3}
$$
以型读取。先在每个指标上取窄法向时空磨光，应力从属固定宏观内菱形，故交织。确切地，对所属代数中的有界截断交织，在光滑两槽上以应力图界撤截断。两侧输入及被配槽分别在普通物理能量或双份总能量的各阶图上有共同上盖，因为 $C_i^\rho$ 的共同导数有界。逐项用零面型的连续性再撤厚度。无需 $T_{R_i,D,i}$ 的普通算子范数一致有界。

由内腿稿 (3)，(3) 左侧换成 $A_i'$ 的误差至多 $C_{\epsilon,K,\rho}D^{-1/7}$。由中央稿 (1)，右侧的 $T_{R_i,D,i}x_i$ 换成 $v_i^x$，超滤上极限代价同阶。两处都只用固定阶负 $a$ 图，对侧用 $C_i^\rho$ 两向共同导数上盖。先取超滤，再送 $D$ 到无穷，得到
$$
       \lim_\omega\big(\langle A_i'\eta_i,C_i^\rho x_i\rangle
                    -\langle\eta_i,C_i^\rho v_i^x\rangle\big)=0 .
$$
这时改回 $w_i$ 只需 $(1+A'_i)$ 图误差 $O(\epsilon)$。加 $\lambda$ 后送 $\epsilon$ 到零，利用 $(\lambda+A'_i)w_i=Y_i$ 和 $C_i^\rho$ 的作用，得 (2)。
## 由预解到全部横轴

用选表时的图逼近，(2) 对 $x=(\lambda+Q^0)^{-1}v$ 仍成立，故
$$
       \mathcal C^*[(\lambda+A_i')^{-1}]\mathcal C
                               =(\lambda+Q^0)^{-1}
$$
在 $\mathcal V$ 上成立。正有理 $\lambda$ 取遍后按范数连续扩至正实轴。对 $\lambda$ 求导，误差界只读 $\lambda$ 的紧内段，得平方预解的同一压缩。两份预解作用的范数相同，故为向量等式
$$
         [(\lambda+A_i')^{-1}]\mathcal C
                       =\mathcal C(\lambda+Q^0)^{-1}.               \tag{4}
$$
这也说明对每个固定 $K$，$A_i'$ 在输出上谱紧。

核对外尾使用范围。03 [无界横轴外尾 (1)][beyond]的证明用[内盘列 (2)–(3)][disk]、[未阻尼单腿 (1)–(5)][drift]和 02 的[两侧实边 (1)][shift]、[半阶图 (1)][smooth]，只要求新增份可用任意小固定宏观内盘的共同有界列制备、原单位 $a_1,b_1$ 上谱紧。两项分别由空环读数加内盘列构造、空环稿 (4) 的总平移传递满足。具体对任意固定内盘半径 $\delta$，旁腿只作重数，可在 $u$ 以宽 $\delta$、在宏观 $v'$ 以宽 $\delta/R_i^4$ 磨光其列。原 $a_1$ 紧性给先取极限后 $\delta\downarrow0$ 恢复，$R_i^2 b_1$ 无须紧。外尾稿实边的两侧由这一枚盘内列沿 $u$ 正负移位取得，与本次取环的幂率或原始制备无关。取整只改变外尾半径的固定倍率。故在这里对每个 $d>0$，
$$
  \lim_{K\to\infty}\limsup_\omega
       \|\mathbf1_{Q_{1,i}-A_i'>d}\,Y_i\|=0 .                        \tag{5}
$$
因为非负差支在 $|y|\ge K R_i$，且两项强对易。换预解时，差不超过 $d/\lambda^2$ 的部分和余下至多 $1/\lambda$ 倍 (5) 分别控制。令 $K\to\infty$ 再令 $d\downarrow0$，(4) 对 $Q_{1,i}$ 亦成立。取 $\lambda(\lambda+Q_{1,i})^{-1}$ 后送 $\lambda\to\infty$ 得谱紧，故有 (1)。

## 单腿的严格余量

在 $N\mathcal E$ 中限 $b^0,b^->0$。$c_*$ 为 02 [单份正质量 (2)][strict]的统一严格余量。对 $z$ 取包含它的表，则
$$
      \boxed{\qquad
            \langle a\rangle_z+\tfrac12\langle Q\rangle_z
                              \ge(1+c_*)\|z\|^2 .
        \qquad}                                                     \tag{6}
$$
先取两份额正紧带，再穷尽。$a$ 在双份中精确为 $a_1+a_2$，按型可先取有界截断。$Q\ge Q^0+Q^-$，03 有限窗稿 (2) 将 $Q^-$ 送为第二腿的有限横位置二阶矩 $\sigma_2(y^2)$。因此只须在 $\mathcal C z$ 上分别用
$$
             a_1+Q_1/2\ge1/2+c_*,
               \qquad a_2+\sigma_2(y^2)/2\ge1/2 .
$$
首式在原列真荷紧部分用 02 严格余量稿证明 (3) 的有界截断法。外轴 $k_1/\sqrt{b_1},\sqrt{b_1}Y_1$ 传入 Weyl 关系，内项分在各自的一侧与外轴平方对易，只保留各自与固定小常数的较小值。两有界内项逐项有和的统一正下界，故不会因下半连续损失。第二式须说明为何只有可见矩也够。由输入输出的有限横窗交织，$\sigma_2(y)$ 在像上是 $G^-$，且 $\sigma_2(y^2)\ge (G^-)^2/b^-$。不直接用原列 $Y_2$，改按下一段检验与第二腿动量的 Weyl 关系。
在双份物理能量紧超积中，$\sigma_2(g)$ 直接由原网第二腿的 $H_g$ 传递，横平移 $e^{it k_2}$ 使它的测量坐标增加 $t$（随坐标定向也可统一变号）。此式先对紧光滑窗由原列协变，再按单调类扩张。总量等于 $b_2$ 且二阶矩有限的事件约化该群与 $b_2$。像向量支在这个事件中，前一条用 03 有限窗稿 (1)，后一条由 $Q^-\le Q$。在此事件的正 $b_2$ 带上
$$
    \frac{\sigma_2(y)}{\sqrt{b_2}},\quad \frac{k_2}{\sqrt{b_2}}
$$
构成一对 Weyl 坐标，因可按 $b_2$ 读上述平移式。又 $2a_2\ge k_2^2/b_2$，$\sigma_2(y^2)\ge\sigma_2(y)^2/b_2$。对任一两型有限的像向量即得第二式，毋须两腿分别的平移保持像空间，也毋须事件约化 $a_2$。组合即证 (6)。未在此处要求同一波对另一追踪中心也有正规支撑。

[normal]: ../../20261211-ising-c4-03-even-channel/lane/normal.md
[ring]: ../../20261211-ising-c4-03-even-channel/lane/ring.md
[share]: ../../20261211-ising-c4-03-even-channel/lane/share.md
[cut]: ../../20261211-ising-c4-03-even-channel/remote/column.md
[beyond]: ../../20261211-ising-c4-03-even-channel/cone/beyond.md
[disk]: ../../20261211-ising-c4-03-even-channel/cone/farpower.md
[drift]: ../../20261211-ising-c4-03-even-channel/cone/drift.md
[shift]: ../../20261211-ising-c4-02-entropy/beam/shift.md
[smooth]: ../../20261211-ising-c4-02-entropy/beam/smooth.md
[strict]: ../../20261211-ising-c4-02-entropy/beam/strict.md
